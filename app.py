class Student:


    
    def __init__(self, ism, familya, yosh, manzil, ):
        self.ismi = ism
        self.fami = familya
        self.yoshi = yosh
        self.manzili = manzil 
        

    def malumot(self):
        return f"Ismi: {self.ismi}\
                \nFamilyasi: {self.fami}\
                \nYoshi: {self.yoshi}\
                \nManzil: {self.manzili}"

    def tuglgan_yilni_aniqlash(self, hozirgi_yil=2026):
        return f"{hozirgi_yil - self.yoshi}  - yil tug'ilgansiz"


talaba1 = Student("Jahongir","Odilov", 22, "Andijon", 4)
talaba2 = Student("Aziza", "Abdurahmova", 11, "Farg'ona", 1)

print(talaba1.tuglgan_yilni_aniqlash())



# # class Mashina:
# #     def start(self):
# #         return "Mashina yurmoqda"

# #     def stop(self):
# #         return "Mashina to'xtadi "
    
# # m = Mashina()
# # print(m.start())


class Ishchi(Student):
    def __init__(self, ism, familya, yosh, manzil, staj):
        # Student.__init__(self,ism,familya,yosh,manzil)
        super().__init__(ism, familya, yosh, manzil)
        self.staji = staj 
ishchi1 = Ishchi("Ali","Mamasharipov","Andijon", 24, 4)
print(ishchi1.malumot)


