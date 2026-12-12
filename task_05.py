from hit import  CubicalPath, CubicalPoint, CubicalTorus, CubicalSphere
from types_basic import Interval, CubicalEquivalence, CubicalQInv, cubical_uni_axi



# здесь, в тестах, в рамках реализации простейшего "гомотопического калькулятора" показываем, как 
# вообще может выглядеть случаи построения эквивалентностей между различными путями в различных пространствах
def test_interval_equiv_loop_on_sphere():
    interval = Interval()
    sphere = CubicalSphere()

    m1 = sphere.merid(0.0)
    m2 = sphere.merid(0.5)
    loop_on_sphere = m1 * m2.inverse()
    
    # мы можем "преобразовать" интервал в путь на сфере
    def interval_to_loop_on_sphere(interval: Interval) -> CubicalPath:
        return loop_on_sphere

    # путь на сфере всегда стягивается в одну точку, как и интервал
    def loop_on_sphere_to_interval(loop_on_sphere: CubicalPath) -> Interval:
        return interval

    equiv = CubicalEquivalence(
    function=interval_to_loop_on_sphere,
    inverse=CubicalQInv(
        forward=interval_to_loop_on_sphere,
        backward=loop_on_sphere_to_interval,
        forward_backward=lambda p: CubicalPath(interval.degeneracy(p)),
        backward_forward=lambda i: CubicalPath(interval.degeneracy(i)),
        )
    )

    type_path = cubical_uni_axi(Interval, CubicalPath, equiv)

    assert equiv.function(interval) == loop_on_sphere
    assert equiv.inverse.backward(loop_on_sphere) == interval
    assert equiv.inverse.forward_backward(loop_on_sphere).start == loop_on_sphere
    assert equiv.inverse.forward_backward(loop_on_sphere).end == loop_on_sphere

    return True


# как пример того, как может работать калькулятор, показываем реализацию эквивалентности
# интервала и точки
def test_interval_equiv_point():
    interval = Interval()
    point = CubicalPoint()

    # интервал всегда можно стянуть в одну точку
    def interval_to_point(i: Interval) -> CubicalPoint:
        return point
    
    # обратное тоже верно: точку можно "вытянуть" в интервал
    def point_to_interval(p: CubicalPoint) -> Interval:
        return interval

    point_interval_equiv = CubicalEquivalence(
        function =interval_to_point,
        inverse=CubicalQInv(
            forward=interval_to_point,
            backward=point_to_interval,
            forward_backward=lambda p: CubicalPath(interval.degeneracy(p)), 
            backward_forward=lambda i: CubicalPath(interval.degeneracy(i)),
        )
    )

    assert point_interval_equiv.function(interval) == point
    assert point_interval_equiv.inverse.backward(point) == interval

    path_fwd_back = point_interval_equiv.inverse.forward_backward(point)        
    assert (path_fwd_back.start, path_fwd_back.end) == (point, point)   

    path_bck_fwd = point_interval_equiv.inverse.backward_forward(interval)  
    assert (path_bck_fwd.start, path_bck_fwd.end) == (interval, interval)   

    point_type_path = cubical_uni_axi(Interval, CubicalPoint, point_interval_equiv)     

    return True

# дополнительный вид эквивалентности: петля на сфере стягивается в точку 
def test_loop_sphere_equiv_point():
    interval = Interval()
    point = CubicalPoint()
    sphere = CubicalSphere()

    m1 = sphere.merid(0.0)
    m2 = sphere.merid(0.5)
    loop_on_sphere = m1 * m2.inverse()

    def point_to_loop_on_sphere(p: CubicalPoint) -> CubicalPath:
        return loop_on_sphere

    def loop_on_sphere_to_point(path: CubicalPath) -> CubicalPoint:
        return point

    point_to_loop_equiv = CubicalEquivalence(
        function=point_to_loop_on_sphere,
        inverse= CubicalQInv(    
            forward = point_to_loop_on_sphere,
            backward =loop_on_sphere_to_point,
            forward_backward= lambda path: CubicalPath(interval.degeneracy(path)),   
            backward_forward=lambda p: CubicalPath(interval.degeneracy(p)),
        )
    )

    assert loop_on_sphere.start == sphere.north and loop_on_sphere.end == sphere.north   
    assert point_to_loop_equiv.function(point) == loop_on_sphere
    assert point_to_loop_equiv.inverse.backward(loop_on_sphere) == point

    path_fwd_bck = point_to_loop_equiv.inverse.forward_backward(loop_on_sphere)
    assert (path_fwd_bck.start, path_fwd_bck.end) == (loop_on_sphere, loop_on_sphere)

    path_bck_fwd = point_to_loop_equiv.inverse.backward_forward(point)  
    assert (path_bck_fwd.start, path_bck_fwd.end) == (point, point)   

    point_loop_type_path = cubical_uni_axi(CubicalPoint, CubicalPath, point_to_loop_equiv)  
    return True



def topological_calc_tests():
    test_interval_equiv_loop_on_sphere()
    test_interval_equiv_point()
    test_loop_sphere_equiv_point()
    print("Topological calc tests passed successfully!")


topological_calc_tests()
