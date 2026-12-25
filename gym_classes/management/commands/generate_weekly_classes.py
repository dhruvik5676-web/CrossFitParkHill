
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from gym_classes.models import GymClass


class Command(BaseCommand):

    help = "Generate the next session for weekly recurring gym classes."

    def handle(self, *args, **options):

        now = timezone.now()
        generated_count = 0

        recurring_classes = GymClass.objects.filter(
            repeat_weekly=True,
            generated_from__isnull=True,
            is_active=True
        ).select_related('trainer')

        for original in recurring_classes:

            # Find the latest session in this recurring series.
            latest_session = GymClass.objects.filter(
                models_q(original)
            ).order_by('-schedule').first()

            if latest_session is None:
                latest_session = original

            # Generate only after the latest session has passed.
            if latest_session.schedule > now:
                continue

            next_schedule = latest_session.schedule + timedelta(days=7)

            # Skip missed weeks and generate the next future occurrence.
            while next_schedule <= now:
                next_schedule += timedelta(days=7)

            if (
                original.repeat_until
                and next_schedule.date() > original.repeat_until
            ):
                continue

            # Prevent duplicate sessions.
            already_exists = GymClass.objects.filter(
                generated_from=original,
                schedule=next_schedule
            ).exists()

            if already_exists:
                continue

            GymClass.objects.create(
                name=original.name,
                description=original.description,
                trainer=original.trainer,
                trainer_name=original.trainer_name,
                duration_minutes=original.duration_minutes,
                capacity=original.capacity,
                level=original.level,
                schedule=next_schedule,
                is_active=True,
                repeat_weekly=False,
                repeat_until=None,
                generated_from=original
            )

            generated_count += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"Generated {original.name}: {next_schedule}"
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Finished. {generated_count} weekly class(es) generated."
            )
        )


def models_q(original):
    from django.db.models import Q

    return (
        Q(id=original.id)
        | Q(generated_from=original)
    )
