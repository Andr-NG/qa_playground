import pytest


@pytest.mark.parametrize("b", [4, 5, 6])
@pytest.mark.parametrize("a", [1, 2, 3])
def test_get_ints(a, b) -> None:
    print(a, b)

for el in [1, 2, 3]:
    for em in [4, 5, 6]:
        print(el, em)