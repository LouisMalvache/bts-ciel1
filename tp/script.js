var MaDiv = document.getElementById("Methode2");
MaDiv.addEventListener("click", ChangeClasse);

MaDiv = document.getElementById("Methode3");
MaDiv.addEventListener("mouseenter", Changervisi); 

function ChangeClasse(evenement) {
    evenement.target.id= "newmethodee"; 
}

function Changervisi(evenement) {
    evenement.target.style.visibility = "hidden"; 
}