import unittest
from typing import NamedTuple


class testMyFirstCalc(unittest.TestCase):






    def test_diff(self):

        summery = 5-2

        assert summery==3,"our code did not suport diff "


    def test_summery(self):
        num1 = 3
        num2 = 7

        summery =num1 + num2


        assert summery==9,"our code did not suport summery "
        result=summery*2
        print (result)

    def test_multiple(self):
        num1 = 3
        num2 = 7
        num3=5
        num4=9
        multiple = num1 * self.num2
        multiple2 = num3 * num4
        assert multiple==7,"our code did not suport multiple "

    def test_name_length(self):
        name = "Noa"
        length = len(name)
        assert length==3,"name length is not as expected "

    def test_name(self):
        name = "Noa"
        length = len(name)
        assert length<5,"name length is not as expected "
