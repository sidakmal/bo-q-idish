
class Hayvon:
    def harakatlanish(self):
        return f"hayvon kuladi"
hayvon1 = Hayvon()
print(hayvon1.harakatlanish())

class qush:
    def harakatlanish(self):
        return f"qush uchadi"
qush1 = qush()
print(qush1.harakatlanish)


#2

class Texnika:
    def ishlash(self):
        return f"texnika"
texnika=Texnika()
print(texnika.ishlash())

class Telefon(Texnika):
    def ishlash(self):
       return f"telefon"
    
tel=Telefon()
print(tel.ishlash())

class Kompyuter(Texnika):
    def ishlash(self):
       return f"Kompyuter"
komp=Kompyuter()
print(komp.ishlash())

#3

class Oquvchi:
    def oqish(self):
        return f"O'quvchi"
oqi=Oquvchi()
print(oqi.oqish())

class Talaba(Oquvchi):
    def oqish(self):
        return f"Talaba bu"
talaba=Talaba()
print(talaba.oqish())

class MaktabOquvchisi(Oquvchi):
    def oqish(self):
        return f"maktab o'quvchisi"
maktab=MaktabOquvchisi()
print(maktab.oqish())

#4

class Meva:
    def tamin(self):
        return f"meva bu"
meva=Meva()
print(meva.tamin())

class Olma(Meva):
    def tamin(self):
        return f"olma bu"
olma=Olma()
print(olma.tamin())

class Banan(Meva):
    def tamin(self):
        return f"Banan"
banan=Banan()
print(banan.tamin())

#5
class Mashina:
    def info(self):
        return f"Mashina bu"
mashina=Mashina()
print(mashina.info())

class Avtobus:
    def info(self):
        return f"Avtobus bu "
avtobus=Avtobus()
print(avtobus.info())

class Velosiped:
    def info(self):
       return f"Veloped"




