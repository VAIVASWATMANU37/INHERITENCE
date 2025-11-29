class PERSON(object):
    def __init__(self,IDN,NAME):
        self.IDN = IDN
        self.NAME = NAME
    def display(self):
        print(self.NAME)
        print(self.IDN)

class EMPLOYE(PERSON):
    def __init__(self,IDN,NAME,SALARY,POST):
        self.SALARY = SALARY
        self.POST = POST
        PERSON.__init__(self,NAME,IDN)
A=EMPLOYE("CHARLES",694206972,3700000,"NBH")
A.display()