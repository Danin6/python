class digitalschool(ABC):
    def showschoolinfo(self):
        print(f"City: {self._grad}")
        print(f"Country: {self._drzava}")
        print(f"Courses Offered: {', '.join(self._kursevi)}")

    @abstractmethod
    def organize_hackathon(self):
        pass


class dssarajevo(digitalschool):
    def __init__(self, ime, grad, drzava, kursevi, broj_studenata):
        super().__init__(ime, grad, drzava, kursevi)
        self.__broj_studenata = broj_studenata

    @property
    def broj_studenata(self):
        return self.__broj_studenata

    @broj_studenata.setter
    def broj_studenata(self, broj_studenata):
        self.__broj_studenata = broj_studenata

    def SCF(self):
        print(f"{self.ime} has invited you to the spring code fest")

    @abstractmethod
    def organize_hackathon(self):
        print(f"{self._ime} is organizing a hackathon in {self._grad}, {self._drzava}.")
        print(f"hackathon is organized by dssarajevo and it is a coding competition lasting 2 days")
        raise NotImplementedError("metoda nije implementirana")


school1 = dssarajevo("Digital School Sarajevo", "Sarajevo", "Bosnia and Herzegovina", ["Python", "JavaScript", "Data Science"], 500)

school1.showschoolinfo()
school1.SCF()
school1.organize_hackathon()