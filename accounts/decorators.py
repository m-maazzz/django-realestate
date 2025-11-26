from django.core.exceptions import PermissionDenied

def agent_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.is_agent:
            return view_func(request, *args, **kwargs)
        else:
            raise PermissionDenied
    return wrapper
