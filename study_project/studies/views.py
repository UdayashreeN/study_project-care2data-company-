import logging

from django.shortcuts import render, redirect, get_object_or_404
from .models import Study
from .forms import StudyForm


# Create logger
logger = logging.getLogger('studies')


def study_list(request):

    try:

        studies = Study.objects.all()

        logger.info("Study list page loaded")

        # BULK DELETE
        if request.method == "POST":

            ids = request.POST.getlist("study_ids")

            Study.objects.filter(id__in=ids).delete()

            logger.info(f"Deleted studies with IDs: {ids}")

            return redirect('study_list')

        return render(request, 'studies/study_list.html', {'studies': studies})

    except Exception as e:

        logger.error(f"Error loading study list: {str(e)}")

        return render(request, 'studies/study_list.html', {'studies': []})


def add_study(request):

    try:

        form = StudyForm(request.POST or None)

        if form.is_valid():

            study = form.save()

            logger.info(f"New study added: {study.study_name}")

            return redirect('study_list')

        return render(request, 'studies/add_study.html', {'form': form})

    except Exception as e:

        logger.error(f"Error adding study: {str(e)}")

        return render(request, 'studies/add_study.html', {'form': form})


def view_study(request, id):

    try:

        study = get_object_or_404(Study, id=id)

        logger.info(f"Viewed study ID: {id}")

        return render(request, 'studies/view_study.html', {'study': study})

    except Exception as e:

        logger.error(f"Error viewing study {id}: {str(e)}")

        return redirect('study_list')


def edit_study(request, id):

    try:

        study = get_object_or_404(Study, id=id)

        form = StudyForm(request.POST or None, instance=study)

        if form.is_valid():

            form.save()

            logger.info(f"Study updated: ID {id}")

            return redirect('study_list')

        return render(request, 'studies/edit_study.html', {'form': form})

    except Exception as e:

        logger.error(f"Error editing study {id}: {str(e)}")

        return redirect('study_list')