from django.shortcuts import render
from .models import Libro

def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, 'biblioteca/lista_libros.html', {'libros': libros}) 



from .forms import LibroForm
from django.shortcuts import redirect  
from django.contrib.auth.decorators import login_required

@login_required
def crear_libro(request):
    form = LibroForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('lista_libros')

    return render(request, 'biblioteca/form_libro.html', {'form': form})  




from django.shortcuts import get_object_or_404, redirect, render
from .models import Libro
from .forms import LibroForm 

@login_required
def editar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    form = LibroForm(request.POST or None, instance=libro)

    if form.is_valid():
        form.save()
        return redirect('lista_libros')

    return render(request, 'biblioteca/form_libro.html', {'form': form}) 


from django.shortcuts import get_object_or_404 
from django.contrib.admin.views.decorators import staff_member_required 

@staff_member_required
def eliminar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)

    if request.method == 'POST':
        libro.delete()
        return redirect('lista_libros')

    return render(request, 'biblioteca/eliminar_libro.html', {'libro': libro})