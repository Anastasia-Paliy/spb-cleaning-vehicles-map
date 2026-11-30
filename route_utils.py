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
