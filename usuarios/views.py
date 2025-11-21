from django.shortcuts import HttpResponse, render

def vista_usuario(request):
    return HttpResponse("Ventana de Usuarios")

def login(request):
    datos = "Ventana de Login"
    return render(request, 'usuarios.html', {
        'mensaje' : datos
    })