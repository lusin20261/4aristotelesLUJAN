print("=======================================")
print("     mi calculadora")      
print("=======================================")
while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. sumar")       
    print("2. restar")          
    print("3. multipicar")
    print("4. dividir")
    print("5. salir")
    print("----------------------------------------------------")

    opcion = input("elige una opción: ")
    if opcion == "1":
      num1 = input("Ingrese el primer número:")
      num1 = int(num1)
      num2 = input("Ingrese el segundo número:")
      num2 = int(num2)
      print("El resultado de la suma es:",num1+num2)
    elif opcion == "2":
        num1 = input("Ingrese el primer número:")
        num1 = int(num1)
        num2 = input("Ingrese el segundo número:")
        num2 = int(num2)
        print("El resultado de la resta es:",num1-num2)
          
    elif opcion == "3":
        num1 = input("Igrese el primer número:")     
        num1 = int(num1)
        num2 = input("ingrese el segundo número:")
        num2 = int(num2)     
        print("El resultado de la multiplicación:",num1.num2)
    elif opcion == "4":
         num1 = input("Ingrese el primer número:")
         num1 = int(num1)
         num2 = input("Ingrese el segundo número:")
         num2 = int(num2)
         print("El resultado de la división:",num1/num2)

    elif opcion == "5":
     print("!Gracias por usar la calculadora!")
     break    

else:
    print("Opción incorrecta. Intenta nuevamente.")



print("===============================")
print("       hasta pronto   ")
print("===============================")