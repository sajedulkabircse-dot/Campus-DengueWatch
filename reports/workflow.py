from django import forms
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Report


class SprayForm(forms.Form):
    after_photo = forms.ImageField()
    note = forms.CharField()


def is_admin(user):
    return user.role == 'ADMIN' or user.is_superuser


@login_required
def dashboard(request):
    user = request.user
    if is_admin(user):
        reports = Report.objects.all()
    elif user.role == 'AUTHORITY':
        reports = Report.objects.filter(assigned_to=user)
    else:
        reports = Report.objects.filter(user=user)
    teams = get_user_model().objects.filter(role='AUTHORITY', is_active=True)
    return render(request, 'reports/dashboard.html',
                  {'reports': reports, 'teams': teams, 'is_admin': is_admin(user)})


@login_required
@require_POST
def assign(request, pk):
    if not is_admin(request.user):
        raise PermissionDenied
    report = get_object_or_404(Report, pk=pk, status__in=['VISIBLE', 'ASSIGNED'])
    report.assigned_to = get_object_or_404(
        get_user_model(), pk=request.POST.get('team') or 0, role='AUTHORITY')
    report.status = 'ASSIGNED'
    report.save()
    messages.success(request, 'Spray team assigned.')
    return redirect('dashboard')


@login_required
@require_POST
def spray(request, pk):
    report = get_object_or_404(Report, pk=pk, assigned_to=request.user, status='ASSIGNED')
    form = SprayForm(request.POST, request.FILES)
    if form.is_valid():
        report.after_photo = form.cleaned_data['after_photo']
        report.resolved_note = form.cleaned_data['note']
        report.status = 'SPRAYED'
        report.save()
        messages.success(request, 'Work update saved.')
    else:
        messages.error(request, 'Valid after photo and note are required.')
    return redirect('dashboard')


@login_required
@require_POST
def delete(request, pk):
    if not is_admin(request.user):
        raise PermissionDenied
    get_object_or_404(Report, pk=pk).delete()
    messages.success(request, 'Report deleted.')
    return redirect('dashboard')
