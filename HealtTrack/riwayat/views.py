from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import Tracker
from .forms import TrackerForm # kita buat form sendiri nanti


# READ - daftar semua data

def tracker_list(request):
    trackers = Tracker.objects.filter(user=request.user)
    return render(request, 'tracker_list.html', {'trackers': trackers})

# CREATE - tambah data baru

def tracker_create(request):
    if request.method == 'POST':
        form = TrackerForm(request.POST)
        if form.is_valid():
            tracker = form.save(commit=False)
            tracker.user = request.user
            tracker.save()
            return redirect('tracker_list')
    else:
        form = TrackerForm()
    return render(request, 'tracker_form.html', {'form': form, 'title': 'Tambah Data Tracker'})

# UPDATE - edit data

def tracker_update(request, pk):
    tracker = get_object_or_404(Tracker, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TrackerForm(request.POST, instance=tracker)
        if form.is_valid():
            form.save()
            return redirect('tracker_list')
    else:
        form = TrackerForm(instance=tracker)
    return render(request, 'tracker_form.html', {'form': form, 'title': 'Edit Data Tracker'})

# DELETE - hapus data
def tracker_delete(request, pk):
    tracker = get_object_or_404(Tracker, pk=pk, user=request.user)
    if request.method == 'POST':
        tracker.delete()
        return redirect('tracker_list')
    return render(request, 'tracker_confirm_delete.html', {'tracker': tracker})

from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

#login
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('tracker_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def tracker_list(request):
    trackers = Tracker.objects.filter(user=request.user).order_by('-tanggal')
    return render(request, 'tracker_list.html', {'trackers': trackers})


@login_required
def dashboard(request):
    trackers = Tracker.objects.filter(user=request.user).order_by('-tanggal')
    total_catatan = trackers.count()
    terakhir = trackers.first()  # data terbaru

    # Hitung BMI jika ada data terakhir
    bmi = None
    kategori = None
    if terakhir and terakhir.tinggi_badan and terakhir.berat_badan:
        tinggi_meter = terakhir.tinggi_badan / 100  # ubah cm → meter
        bmi = round(terakhir.berat_badan / (tinggi_meter ** 2), 2)

        # Kategori BMI
        if bmi < 18.5:
            kategori = "Kurus"
        elif 18.5 <= bmi < 25:
            kategori = "Normal"
        elif 25 <= bmi < 30:
            kategori = "Kelebihan berat badan"
        else:
            kategori = "Obesitas"

    context = {
        "total_catatan": total_catatan,
        "terakhir": terakhir,
        "bmi": bmi,
        "kategori": kategori,
    }
    return render(request, "dashboard.html", context)


