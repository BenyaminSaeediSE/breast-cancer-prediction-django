import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from django.shortcuts import render
from ai_model.predict import predict


def home(request):

    result = None
    probability = None

    if request.method == 'POST':

        data = [
            float(request.POST.get('mean_radius',0)),
            float(request.POST.get('mean_texture',0)),
            float(request.POST.get('mean_perimeter',0)),
            float(request.POST.get('mean_area',0)),
            float(request.POST.get('mean_smoothness',0)),
            float(request.POST.get('mean_compactness',0)),
            float(request.POST.get('mean_concavity',0)),
            float(request.POST.get('mean_concave_points',0)),
            float(request.POST.get('mean_symmetry',0)),
            float(request.POST.get('mean_fractal_dimension',0)),

            float(request.POST.get('radius_error',0)),
            float(request.POST.get('texture_error',0)),
            float(request.POST.get('perimeter_error',0)),
            float(request.POST.get('area_error',0)),
            float(request.POST.get('smoothness_error',0)),
            float(request.POST.get('compactness_error',0)),
            float(request.POST.get('concavity_error',0)),
            float(request.POST.get('concave_points_error',0)),
            float(request.POST.get('symmetry_error',0)),
            float(request.POST.get('fractal_dimension_error',0)),

            float(request.POST.get('worst_radius',0)),
            float(request.POST.get('worst_texture',0)),
            float(request.POST.get('worst_perimeter',0)),
            float(request.POST.get('worst_area',0)),
            float(request.POST.get('worst_smoothness',0)),
            float(request.POST.get('worst_compactness',0)),
            float(request.POST.get('worst_concavity',0)),
            float(request.POST.get('worst_concave_points',0)),
            float(request.POST.get('worst_symmetry',0)),
            float(request.POST.get('worst_fractal_dimension',0))
        ]

        prediction, probability = predict(data)

        if prediction == 0:
            result = "Benign Tumor"
        else:
            result = "Malignant Tumor"

    return render(request, 'home.html', {
        'result': result,
        'probability': round(probability*100,2) if probability else None
    })