from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def pessoa_list(request):
    data = [
        {
            "nome": "Carlos",
            "email": "carlos@email.com"
        },
        {
            "nome": "João",
            "email": "joão@email.com"
        }
    ]
    return Response(data)
