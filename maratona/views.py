from django.shortcuts import render
from django.http import HttpResponse
from .models import Maratona
from django.templatetags.static import static


def inserir (request):
	if request.method=='GET':
		return render(request,'inserir.html')

	elif request.method=='POST':
		turma=request.POST.get('turma')
		lista=request.POST.get('lista')
		nomes=lista.split('\n')
		for nome in nomes:
			print(turma,nome)
			objeto=Maratona(turma=turma,nome=nome)
			objeto.save()
		return HttpResponse('ALUNOS INSERIDOS')

def camiseta (request):
	objeto=Maratona.objects.all()
	context={'objeto':objeto}
	for aluno in objeto:
		print(aluno.id,aluno.nome)
	return render(request,'camiseta.html',context)

def fase_1 (request):
	if request.method=='GET':
		return render(request,'fase_1.html')
	else:
		fase=request.POST.get('fase')
		numero=request.POST.get('numero')
		valor=request.POST.get('habilitado')
		if valor !='1':
			valor=0
		objeto=Maratona.objects.get(id=numero*1)
		if fase=='1':
			objeto.fase1=valor*1
		if fase=='2':
			objeto.fase2=valor*1
		if fase=='3':
			objeto.fase3=valor*1
		if fase=='4':
			objeto.fase4=valor*1
		if fase=='5':
			objeto.fase5=valor*1
		if fase=='6':
			objeto.fase6=valor*1
		if fase=='7':
			objeto.fase7=valor*1
		if fase=='8':
			objeto.fase8=valor*1
		if fase=='9':
			objeto.fase9=valor*1
		
		objeto.save()
		
		return render(request,'fase_1.html')
		
def relatorio(request):
	objeto=Maratona.objects.all()
	txt='<center><h1>RELATÓRIO</h1></center>'
	txt=txt+'<table border=1>'
	maior=0
	txt=txt+'<tr><th>NOME</th><th>PERFIL PEDAGÓGICO</th></tr>'
	for aluno in objeto:
		txt=txt+'<tr><td>'+aluno.nome+'</td><td>'
		if aluno.fase1==0:
			txt=txt+'- Necessário trabalhar a alfabetização.<br>'
		if aluno.fase2==0:
			txt=txt+'- Há necessidade de escrita e leitura de frases.<br>'
		if aluno.fase3==0:
			txt=txt+'- Há necessidade de trabalhar inferências.<br>'
		if aluno.fase4==0:
			txt=txt+'- É necessário trabalhar textos para que o aluno saiba o que é real e o que é uma opinião do autor.<br>'
		if aluno.fase5==0:
			txt=txt+'<br>- É necessário trabalhar as quatro operações.'
		if aluno.fase6==0:
			txt=txt+'<br>- O aluno precisa reconhecer as figuras geométricas e suas características.'
		if aluno.fase7==0:
			txt=txt+'<br>- É necessário trabalhar com conversões de unidade.'
		if aluno.fase8==0:
			txt=txt+'<br>- Trabalhar gráficos de barras para retirar informações.'
		if aluno.fase9==0:
			txt=txt+'<br>- Trabalhar sequências lógicas.'
		txt=txt+'</td></tr>'
	txt=txt+'</table>'
	return HttpResponse(txt)

def placar(request):
	objeto=Maratona.objects.all()
	maior=9
	txt='<center><h1>MARATONA</h1></center>'
	txt=txt+'<table border=0 width=100%>'
	txt=txt+'<tr><th>TRAJETO</th></tr>'
	r_url=static('imgs/corredor.png')
	for i in range(maior,-1,-1):
		for aluno in objeto:
			soma=(aluno.fase1*1)+(aluno.fase2*1)+(aluno.fase3*1)+(aluno.fase4*1)+(aluno.fase5*1)+(aluno.fase6*1)+(aluno.fase7*1)+(aluno.fase8*1)+(aluno.fase9*1)
			if i==soma:
				txt=txt+'<tr style="height:3em"><td style=font-size:2em>'+str(aluno.id)+'<img src="'+r_url+'" style="height:1em;position:absolute;left:'+str(5+(i*90/9))+'%"></td></tr>'
	txt=txt+'</table>'
	txt=txt+'<script>'
	txt=txt+'setInterval(function(){window.location.reload();}, 5000);'
	txt=txt+'</script>'
	return HttpResponse(txt)
