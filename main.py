from abc import ABC, abstractmethod
class Hayvon(ABC):
    def __init__(self, nomi):
        self.nomi = nomi
    @abstractmethod
    def tuv(self):
        pass
    @abstractmethod
    def yurish(self):
        pass
class It(Hayvon):
    def __init__(self, nomi):
        super().__init__(nomi)
    def tuv(self):
        return f"{self.nomi} tuvdi"
    def yurish(self):
        return f"{self.nomi} yurdi"
class Mushuk(Hayvon):
    def __init__(self, nomi):
        super().__init__(nomi)
    def tuv(self):
        return f"{self.nomi} tuvdi"
    def yurish(self):
        return f"{self.nomi} yurdi"
class Qush(Hayvon):
    def __init__(self, nomi):
        super().__init__(nomi)
    def tuv(self):
        return f"{self.nomi} tuvdi"
    def yurish(self):
        return f"{self.nomi} uchdi"
it = It("It")
mushuk = Mushuk("Mushuk")
qush = Qush("Qush")
print(it.tuv())
print(it.yurish())
print(mushuk.tuv())
print(mushuk.yurish())
print(qush.tuv())
print(qush.yurish())
class Kitob:
    def __init__(self, nomi, muallifi):
        self.nomi = nomi
        self.muallifi = muallifi
class Romani(Kitob):
    def __init__(self, nomi, muallifi, janri):
        super().__init__(nomi, muallifi)
        self.janri = janri
class Dostoni(Kitob):
    def __init__(self, nomi, muallifi, davri):
        super().__init__(nomi, muallifi)
        self.davri = davri
romani = Romani("Qalbim", "Muallif", "Sevgi")
dostoni = Dostoni("Hayotim", "Muallif", "Zamonaviy")
print(romani.nomi, romani.muallifi, romani.janri)
print(dostoni.nomi, dostoni.muallifi, dostoni.davri)
class Talaba:
    def __init__(self, ismi, familiyasi):
        self.ismi = ismi
        self.familiyasi = familiyasi
class Student(Talaba):
    def __init__(self, ismi, familiyasi, guruh):
        super().__init__(ismi, familiyasi)
        self.guruh = guruh
student = Student("Ism", "Familiya", "Guruh")
print(student.ismi, student.familiyasi, student.guruh)
class Oqituvchi:
    def __init__(self, ismi, familiyasi):
        self.ismi = ismi
        self.familiyasi = familiyasi
class Professor(Oqituvchi):
    def __init__(self, ismi, familiyasi, fan):
        super().__init__(ismi, familiyasi)
        self.fan = fan
professor = Professor("Ism", "Familiya", "Fan")
print(professor.ismi, professor.familiyasi, professor.fan)