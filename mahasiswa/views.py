from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Mahasiswa


def index(request):
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswa/index.html', context)

@login_required(login_url='/accounts/login/')

def daftar_mahasiswa(request):
    mahasiswas = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/daftar.html', {'mahasiswas': mahasiswas})


def tambah_mahasiswa(request):
    if request.method == 'POST':
        nim = request.POST['nim']
        nama = request.POST['nama']
        programstudi = request.POST['programstudi']
        alamat = request.POST['alamat']
        angkatan = request.POST['angkatan']

        if not nim or not nama or not programstudi or not alamat or not angkatan:
            error = 'Semua field wajib diisi!'
            return render(request, 'mahasiswa/tambah.html', {'error': error})

        Mahasiswa.objects.create(
            nim=nim,
            nama=nama,
            programstudi=programstudi,
            alamat=alamat,
            angkatan=angkatan
        )

        return redirect('daftar_mahasiswa')

    return render(request, 'mahasiswa/tambah.html')


def edit_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)

    if request.method == 'POST':
        nim = request.POST['nim']
        nama = request.POST['nama']
        programstudi = request.POST['programstudi']
        alamat = request.POST['alamat']
        angkatan = request.POST['angkatan']

        if not nim or not nama or not programstudi or not alamat or not angkatan:
            error = 'Semua field wajib diisi!'
            return render(request, 'mahasiswa/edit.html', {
                'mhs': mhs,
                'error': error
            })

        mhs.nim = nim
        mhs.nama = nama
        mhs.programstudi = programstudi
        mhs.alamat = alamat
        mhs.angkatan = angkatan
        mhs.save()

        return redirect('daftar_mahasiswa')

    return render(request, 'mahasiswa/edit.html', {'mhs': mhs})


def hapus_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)
    mhs.delete()
    return redirect('daftar_mahasiswa')