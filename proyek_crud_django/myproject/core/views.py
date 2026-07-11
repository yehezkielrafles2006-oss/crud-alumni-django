from django.shortcuts import render, redirect, get_object_or_404
from .models import Alumni
from .forms import AlumniForm


# READ – Tampilkan daftar alumni
def list_alumni(request):
    data = Alumni.objects.all()
    return render(request, 'core/list.html', {
        'alumni_list': data
    })


# CREATE – Tambah data alumni
def tambah_alumni(request):
    form = AlumniForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list_alumni')

    return render(request, 'core/form.html', {
        'form': form,
        'title': 'Tambah Alumni'
    })


# UPDATE – Edit data alumni
def edit_alumni(request, pk):
    # Menggunakan get_object_or_404
    obj = get_object_or_404(Alumni, pk=pk)
    form = AlumniForm(request.POST or None, instance=obj)

    if form.is_valid():
        form.save()
        return redirect('list_alumni')

    return render(request, 'core/form.html', {
        'form': form,
        'title': 'Edit Alumni'
    })


# DELETE – Hapus data alumni + konfirmasi
def hapus_alumni(request, pk):
    # Menggunakan get_object_or_404
    obj = get_object_or_404(Alumni, pk=pk)

    if request.method == "POST":
        obj.delete()
        return redirect('list_alumni')

    return render(request, 'core/konfirmasi_hapus.html', {
        'obj': obj
    })
