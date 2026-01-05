from django.shortcuts import redirect, render
from django.urls import reverse
from rest_framework.test import APIRequestFactory

from .api_views import StudentListCreateAPI
from .models import Course

factory = APIRequestFactory()


def student_list(request):
	# Call the API internally so we keep the template layer thin.
	api_request = factory.get('/api/students/')
	api_response = StudentListCreateAPI.as_view()(api_request)
	students = api_response.data if hasattr(api_response, 'data') else []
	return render(request, 'students/student_list.html', {'students': students})


def add_student(request):
	courses = Course.objects.all()
	error = None

	if request.method == 'POST':
		payload = {
			'name': request.POST.get('name'),
			'email': request.POST.get('email'),
			'age': request.POST.get('age'),
			'course_id': request.POST.get('course_id'),
		}
		api_request = factory.post('/api/students/', payload, format='json')
		api_response = StudentListCreateAPI.as_view()(api_request)

		if api_response.status_code == 201:
			return redirect(reverse('student-list'))
		error = api_response.data.get('error', 'Something went wrong')

	return render(
		request,
		'students/add_student.html',
		{
			'courses': courses,
			'error': error,
		},
	)
