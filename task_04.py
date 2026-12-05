
def test_glue():
    equiv = CubicalEquivalence(
        function=cartesian_to_polar,
        inverse=CubicalQInv(
            forward=cartesian_to_polar,
            backward=polar_to_cartesian,
            forward_backward=lambda y: CubicalPath(lambda t: y),
            backward_forward=lambda x: CubicalPath(lambda t: x)
        )
    )
    c = CartesianPoint(1.0, 1.732)
    p = PolarPoint(2, 1.0472)

    
    type_path = cubical_uni_axi(CartesianPoint, PolarPoint, equiv)
    
    transport = CubicalTransport(type_path)
    fwd = transport.transport(c, Direction(1))   
    bck = transport.transport(fwd, Direction(0))
    print('f', fwd,p) 
    print('b', bck,c) 

    assert polars_close(fwd, p) 
    assert cartesians_close(bck, c) 
    
    print("Glue example test passed successfully!")
    return True
