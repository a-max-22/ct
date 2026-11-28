def test_transform_bottom_top():
    d0 = Direction(0)
    d1 = Direction(1)
    dimensions = [d0, d1]

    f00 = Face(d0, 0)
    f01 = Face(d0, 1)

    cube1 = Cube(dimensions)
    cube2 = Cube(dimensions)

    left: CubicalPath[tuple[float, float]] = CubicalPath(lambda t: (0, t))
    right: CubicalPath[tuple[float, float]] = CubicalPath(lambda t: (1, t))

    middle = fill({'left': left, 'right': right})

    cube1.set_face(f00, left)
    cube1.set_face(f01, middle)
    cube2.set_face(f00, middle)
    cube2.set_face(f01, right)

    composed = cube1.compose(cube2, d0, 1)
    assert composed.get_face(f00) == left
    assert composed.get_face(f01) == right

    # простейшая проверка непрерывности
    assert middle(0.5) == (composed.get_face(f00)(0.5)[1], composed.get_face(f01)(0.5)[1])
