
from django.contrib.auth import logout, login, authenticate
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import F
import logging
import json

from .models import CarMake, CarModel
from .restapis import get_request, analyze_review_sentiments, post_review

logger = logging.getLogger(__name__)


@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    user = authenticate(username=username, password=password)

    response_data = {"userName": username}

    if user is not None:
        login(request, user)
        response_data = {
            "userName": username,
            "status": "Authenticated"
        }

    return JsonResponse(response_data)


@csrf_exempt
def logout_request(request):
    logout(request)
    return JsonResponse({"status": "Logged out"})


def get_all_car_makes(request):
    car_makes = CarMake.objects.all().values(
        'id', 'name', 'description'
    )
    return JsonResponse(list(car_makes), safe=False)


def get_dealerships(request):
    dealerships = get_request('/fetchDealers')

    if dealerships is None:
        return JsonResponse({"status": 500, "dealers": []})

    return JsonResponse({
        "status": 200,
        "dealers": dealerships
    })


def get_dealerships_by_state(request, state):
    if state.lower() == "all":
        return get_dealerships(request)

    dealerships = get_request(f'/fetchDealers/{state}')

    if dealerships is None:
        return JsonResponse({"status": 500, "dealers": []})

    return JsonResponse({
        "status": 200,
        "dealers": dealerships
    })


def get_dealer_details(request, dealer_id):
    dealer = get_request(f'/fetchDealer/{dealer_id}')

    if dealer is None:
        return JsonResponse({"status": 500, "dealer": []})

    if isinstance(dealer, dict) and dealer.get("error"):
        return JsonResponse({"status": 404, "dealer": []})

    return JsonResponse({
        "status": 200,
        "dealer": [dealer]
    })


def get_dealer_reviews(request, dealer_id):
    reviews = get_request(f'/fetchReviews/dealer/{dealer_id}')

    if reviews is None:
        return JsonResponse({"status": 500, "reviews": []})

    for review in reviews:
        result = analyze_review_sentiments(review.get('review', ''))
        review['sentiment'] = (
            result.get('sentiment', 'neutral')
            if result else 'neutral'
        )

    return JsonResponse({
        "status": 200,
        "reviews": reviews
    })


def get_cars(request):
    car_models = CarModel.objects.select_related('car_make').all()

    cars = [
        {
            "CarMake": car.car_make.name,
            "CarModel": car.name
        }
        for car in car_models
    ]

    return JsonResponse({"CarModels": cars})


@csrf_exempt
def add_review(request):
    if request.method != "POST":
        return JsonResponse({"status": 405})

    try:
        data = json.loads(request.body)

        sentiment_result = analyze_review_sentiments(
            data.get('review', '')
        )

        if sentiment_result is None:
            return JsonResponse({"status": 500})

        result = post_review(data)

        if result is None or result.get('error'):
            return JsonResponse({"status": 500})

        return JsonResponse({"status": 200})

    except (json.JSONDecodeError, KeyError, TypeError) as error:
        logger.error(f"Review submission failed: {error}")
        return JsonResponse({"status": 400})

