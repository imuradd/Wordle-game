from main import evaluate_guess

def test_all_green():
    assert evaluate_guess("apple", "apple") == ["green"]*5

def test_simple_yellow_gray():
   
    assert evaluate_guess("crane", "grace") == ["yellow", "green", "green", "gray", "green"]

def test_duplicates_in_target():

    assert evaluate_guess("plane", "hello") == ["gray", "yellow", "gray", "gray", "gray"]

def test_duplicates_in_guess():
 
    status = evaluate_guess("poppy", "apple")
    assert status[0] in ("yellow", "gray")  