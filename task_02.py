def compose_cubes_with_rules(cube1: Cube, system1: System, 
                            cube2: Cube, system2: System,
                            direction: Direction, value: int) -> tuple[Cube, System]:
    
    common_face = Face(direction, value)
    cube1_val = cube1.get_face(common_face)
    cube2_val = cube2.get_face(common_face.opposite())

    # кубы несовместимы, если несовместимы заданные грани
    # или они отсутствуют в кубе
    if not (cube1_val == cube2_val and cube1_val is not None):
        print("vals", cube1_val, cube2_val)
        return None, None 
    
    # проверяем совместимость систем правил
    if system1([common_face]) != system2([common_face]):
        return None, None

    result_cube = cube1.compose(cube2, direction, value)
    result_system = system1.compose(system2, [common_face])
    return result_cube, result_system
