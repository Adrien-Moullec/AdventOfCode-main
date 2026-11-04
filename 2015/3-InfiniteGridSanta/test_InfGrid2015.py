from InfGrid2015 import InfiniteGridSolver, AdjustCoordinate, Person

def test_InfiniteGridSolverPt1():
    assert InfiniteGridSolver(">",1) == 2
    assert InfiniteGridSolver("^>v<",1) == 4
    assert InfiniteGridSolver("^v^v^v^v^v",1) == 2

def test_InfiniteGridSolverPt2():
    assert InfiniteGridSolver("^v",2) == 3
    assert InfiniteGridSolver("^>v<",2) == 3
    assert InfiniteGridSolver("^v^v^v^v^v",2) == 11

def test_InfiniteGridSolverInputError():
    assert InfiniteGridSolver("^v^v",0) == -1
    assert InfiniteGridSolver("^v^v",-5) == -1
    assert InfiniteGridSolver("^v^v",3) == -1
    assert InfiniteGridSolver("^v^v",7) == -1


def test_AdjustCoordinate():
    p = Person()
    assert p.xPos == 0
    assert p.yPos == 0
    AdjustCoordinate(p,">")
    AdjustCoordinate(p,"^")
    assert p.xPos == 1
    assert p.yPos == 1
    AdjustCoordinate(p,"<")
    AdjustCoordinate(p,"v")
    assert p.xPos == 0
    assert p.yPos == 0

def test_PrintPerson():
    p = Person()
    assert str(p) == "0-0"
    p.xPos = 56
    p.yPos = 42
    assert str(p) == "56-42"
