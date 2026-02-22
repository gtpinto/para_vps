from django.db import models

class Maratona(models.Model):
	nome=models.CharField(max_length=50,blank=False)
	turma=models.CharField(max_length=2,blank=False)
	fase1=models.PositiveIntegerField(default=0)
	fase2=models.PositiveIntegerField(default=0)
	fase3=models.PositiveIntegerField(default=0)
	fase4=models.PositiveIntegerField(default=0)
	fase5=models.PositiveIntegerField(default=0)
	fase6=models.PositiveIntegerField(default=0)
	fase7=models.PositiveIntegerField(default=0)
	fase8=models.PositiveIntegerField(default=0)
	fase9=models.PositiveIntegerField(default=0)
	soma=models.PositiveIntegerField(default=0)
	
	def __str__(self) -> str:
		return self.nome
