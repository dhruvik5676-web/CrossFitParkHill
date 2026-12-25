from django.contrib.sessions.middleware import SessionMiddleware


class AdminSessionMiddleware(SessionMiddleware):

    def __init__(self, get_response):
        super().__init__(get_response)
        self.cookie_name = 'admin_sessionid'

    def is_admin_path(self, request):
        return request.path.startswith('/admin/')

    def process_request(self, request):
        if self.is_admin_path(request):
            super().process_request(request)

    def process_response(self, request, response):
        if self.is_admin_path(request):
            return super().process_response(request, response)

        return response


class MemberSessionMiddleware(SessionMiddleware):

    def __init__(self, get_response):
        super().__init__(get_response)
        self.cookie_name = 'member_sessionid'

    def is_member_path(self, request):
        return not request.path.startswith('/admin/')

    def process_request(self, request):
        if self.is_member_path(request):
            super().process_request(request)

    def process_response(self, request, response):
        if self.is_member_path(request):
            return super().process_response(request, response)

        return response