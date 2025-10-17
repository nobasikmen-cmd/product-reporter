from collections import defaultdict
from typing import List, Dict, Any


def generate_average_rating_report(data: List[Dict[str, Any]]) -> List[Dict[str, float]]:
    brand_ratings = defaultdict(list)
    for item in data:
        brand = item['brand']
        rating = item['rating']
        brand_ratings[brand].append(rating)

    report = []
    for brand, ratings in brand_ratings.items():
        avg = sum(ratings) / len(ratings)
        report.append({'brand': brand, 'average_rating': round(avg, 2)})

    report.sort(key=lambda x: x['average_rating'], reverse=True)
    return report