
#from math import e
#from xml.dom import ValidationErr


#paev=input("Sisesta päeva nimetus (näiteks esmaspäev): ")
#1. kui on neljapäev, siis "Huraaa, programmeerimine!
#if paev.lower()=="neljapäev":
 #   print("Huraaa, programmeerimine!")

#2. kui on neljapäev, siis "Huraaa, programmeerimine!, kui on reede, siis "igatsen, programmeerimine
#if paev.lower()=="neljapäev":
  #  print("Huraaa, programmeerimine!")
#else:
 #   print("Igatsen, programmeerida tahaks!")
#3. tööpaevad ja nädalavahetus 
#if paev.lower()=="laupäev" or paev.lower()=="pühapäev":
 #   print("Lõpuks ometi nädalavahetus!")
#else:
    #print("tööpäev, pean tööl käima!")

    # 1-esmaspäev, 2-teispäev, 3-kolmapäev, 4-neljapäev, 5-reede, 6 laupäev, 7-puhapäev
   # päev_number=int(input("sisesta päeva number (1-7): "))
   # if päev_number==1:
    #    print("esmaspäev")
  #  elif päev_number==2:
  #      print("teisepäev")
  #  elif päev_number==3:
  #      print("kolmapäev")
  #  elif päev_number==4:
  #      print("neljapäev")
  #  elif päev_number==5:
    #    print("reede")
   # elif päev_number==6:
   #     print ("laupäev")
  #  elif päev_number==7:
   #     print("puhapäev")
   # else:
       # print("Vale number! Palun sisesta number vahemikus 1-7.")

#a Kui eesnimi on Juku siis lähme Jukuga kinno. Aga teeme seda nii, kui nimi oli kirjutatud suurtähtedega.
#b Lisa valiku, kus Juku vanuse alusel otsustate mis pilet talle vaja osta. (Tee kontroll, kas sisestatud arv on täisarv)

   #<6 aastad  - tasuta
   #6-14 - lastepilet
   #15-65 - täispilet
   #>65 - sooduspilet
   #<0 ja >100 viga andmetega
#eesnimi=input("sisesta eesnimi: ")
#if eesnimi=="Juku":
 #   print("Lähme Jukuga kinno")
 #   vanus=input("sisesta Juku vanus: ")
  #  if vanus.isdigit():
   #     vanus=int(vanus)
      #  if vanus<0 or vanus>100:
      #      print("Viga andmetega")
      #  elif vanus<6:
      #      print("Pilet on tasuta!")
     #   elif vanus<=14:
     #       print("lastepilet")
    #    elif vanus<=65:
   #         print("Täispilet")
   #     else:
  #          print("sooduspilet")
#    else:
 #           print("palun sisesta vanus täisarvune!")


#2 Pinginaabrid
#Küsi kahe inimese nimed. Kui nimed koosnevad ainult tähedest siis  teavita kasutajat, kas nad on täna pinginaabrid või ei mitte.
#nimi1 = input("Sisesta nimi => ").capitalize()
#nimi1 = input("Sisesta nimi")
#nimi2 = input("Sisesta nimi")
#if nimi1.isalpha() and nimi2.isalpha():
#    if nimi1=="Arseni" and nimi2=="Konstantin" or nimi1=="Konstantin" and nimi2=="Arseni"
#        print(f"


 #   pikkus = int(input("Sisestage pikkus: "))
  #  laius = int(input("Sisestage laius: "))

  #  pindala = pikkus * laius
  #  print(f"pindala suurus on {pindala}")
  #  user = input("kas soovite remondi teha? ").capitalize()
  #  if user.isalpha() and user == "Jah" :
    #    hind = float(input("Ruutmeetri hind? "))
  #      if hind>0: 
    #        remondi_hind = hind * pindala
    #        print(f"remondi summa on {remondi_hind}€")
  #          kes = input("kes teeb remondi(ise/töötaja)? ").capitalize()
   #         if kes.isalpha() and kes == "Ise" :
   #             print(f"Siis summa on {remondi_hind}€")
  #          else:
  #              print(f"Siis summa on {remondi_hind + 300}€")
  #      else:
  #          print("Hind ei saa olla negativne!")
  #  else:
  #      print("head aega")
#else:
 #   print("Arvud peavad olema suurem kui 0")
   

# 4 Allahindus

# Leia 30% soodustusega hinna, kui alghind on suurem kui 700


#hind = input("hind:")

#if hind.isdigit():
#    hind = float(hind)
#    if hind > 700:
#        hind *= 0.7
#        print(f"Soodus hind võrdub {hind}")
#else:
#    print("on vaja numbri sesestada")

# try:
#     t=int(input("Sisesta Temperatuur: "))
#     if t>18:
#         print("Soovitatav tasoojus talvel")
#     else:
#         print("võib olla jahe")
# except:
#     print("Palun sisesta temperatuur ujukomaarvuna")

# Pikkus=float(input("Sisesta oma pikkus: "))
# if Pikkus <168:
#     print("tal on lühike kasvu")
# elif Pikkus <=176:
#     print("tal on keskmist kasvu")
# else:
#     if Pikkus >176:
#         print("tal on pikk kasvu")

# try:
#     pikkus = float(snput("Sisesta pikkus:
#     sugu = input("Sisesta sugu (mees/naine): ").lower()
#     if sugu == "mees"
      