from django.db import models


class Course(models.Model):
	course_name = models.CharField(max_length=255)
	duration = models.CharField(max_length=100)

	def __str__(self) -> str:
		return self.course_name


class Student(models.Model):
	name = models.CharField(max_length=255)
	email = models.EmailField(unique=True)
	age = models.PositiveIntegerField()
	course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self) -> str:
		return self.name
