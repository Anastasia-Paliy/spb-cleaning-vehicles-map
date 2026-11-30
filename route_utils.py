import numpy as np
import pandas as pd


def haversine(point1, point2):
    R = 6_371_000  # радиус Земли, м

    lat1, lon1, lat2, lon2 = np.radians(
        [point1[0], point1[1], point2[0], point2[1]]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        np.sin(dlat / 2) ** 2
        + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    )

    return 2 * R * np.arcsin(np.sqrt(a))


def route_length(route):
    return sum(
        haversine(point1, point2)
        for point1, point2 in zip(route[:-1], route[1:])
    )


def get_start(route, prec=9):
    return tuple(round(coord, prec) for coord in route[0])


def get_finish(route, prec=9):
    return tuple(round(coord, prec) for coord in route[-1])


def get_start_and_finish(route, prec=9):
    start = tuple(round(coord, prec) for coord in route[0])
    finish = tuple(round(coord, prec) for coord in route[-1])
    return [start, finish]


def count_boundary_sf_points(row, columns):
    res = 0
    for column in columns:
        lat, lon = row[column]

        res += (
            (lat == row['min_lat']) +
            (lat == row['max_lat']) +
            (lon == row['min_lon']) +
            (lon == row['max_lon'])
        )
    return res


def is_boundary(point, row):
    lat, lon = point

    return (
        lat in (row.min_lat, row.max_lat)
        or lon in (row.min_lon, row.max_lon)
    )
