import keyboard

print("Este programa guarda todo lo que escribes. Pressione 'esc' para sair.")
archivo = open("archivo.txt", "a")
def eventokey(evento):
    archivo.write(evento.name)  
    
keyboard.on_press(eventokey)
keyboard.wait("esc")
archivo.close()


    

