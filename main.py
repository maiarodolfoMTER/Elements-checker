from pyscript import document, display

Elements = {'H' : ['Hydrogen', 1, 1.008], 'B' : ['Boron', 5, 10.81], 'C' : ['Carbon', 6, 12.011], 'N' : ['Nitrogen', 7, 14.007], 'O' : ['Oxygen', 8, 15.999], 'F' : ['Fluorine', 9, 19], 'Si' : ['Silicon', 14, 28.085], 'P' : ['Phosphorus', 15, 30.97], 'S': ['Sulfur', 16, 32.06], 'Cl' : ['Chlorine', 17, 35.45], 'Ge' : ['Germanium', 32, 72.63], 'As' : ['Arsenic', 33, 74.92], 'Se' : ['Selenium', 34, 78.97], 'Br' : ['Bromine', 35, 74.90], 'Sb' : ['Antimony', 51, 121.76], 'Te' : ['Tellurium', 52, 127.6], 'I' : ['Iodine', 53, 126.90], 'Po' : ['Polonium', 84, 209], 'At' : ['Astatine', 85, 210], 'Og' : ['Oganesson', 118, 294], 'He' : ['Helium', 2, 4.00], 'Ne' : ['Neon', 10, 20.17], 'Ar' : ['Argon', 18, 39.94], 'Kr' : ['Krypton', 36, 83.79], 'Xe' : ['Xenon', 54, 131.29], 'Rn' : ['Radon', 86, 222]
}
Element_symbol = {document.getElementById("Element_symbol").value}

def check(e):
    if Element_symbol in Elements:
        Elem_info = Elements.get("Element_symbol",[items])

    else :
        Elem_info = "Element not found. try a non-metallic element!"

    document.querySelector("#output").innerHTML = Elem_info

    