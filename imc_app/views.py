from django.shortcuts import render

def imc_view(request):
    result = None
    categorie = None
    
    if request.method == 'POST':
        poids = float(request.POST.get('poids'))
        taille = float(request.POST.get('taille'))
        
        imc = poids / (taille ** 2)
        result = round(imc, 2)
        
        if imc < 18.5:
            categorie = 'Ondergewicht'
        elif imc < 25:
            categorie = 'Normaal gewicht'
        elif imc < 30:
            categorie = 'Overgewicht'
        else:
            categorie = 'Obesitas'
    
    return render(request, 'imc.html', {
        'result': result,
        'categorie': categorie
    })