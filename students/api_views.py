from typing import Any, Dict

from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .dto import StudentDTO
from .models import Course, Student


def _validate_student_payload(data: Dict[str, Any], *, for_update: bool = False) -> Dict[str, Any]:
    """Validate incoming student payload and return cleaned data."""
    required_fields = ['name', 'email', 'age', 'course_id']
    if not for_update:
        missing = [field for field in required_fields if field not in data]
        if missing:
            raise ValidationError(f"Missing required fields: {', '.join(missing)}")

    cleaned: Dict[str, Any] = {}
    name = data.get('name')
    email = data.get('email')
    age = data.get('age')
    course_id = data.get('course_id')

    if name is not None:
        cleaned['name'] = str(name).strip()

    if email is not None:
        try:
            validate_email(email)
            cleaned['email'] = email
        except ValidationError:
            raise ValidationError('Invalid email format')

    if age is not None:
        try:
            age_int = int(age)
        except (TypeError, ValueError):
            raise ValidationError('Age must be a number')
        if age_int < 5:
            raise ValidationError('Age must be at least 5')
        cleaned['age'] = age_int

    if course_id is not None:
        try:
            course = Course.objects.get(pk=course_id)
        except Course.DoesNotExist as exc:
            raise ValidationError('Course not found') from exc
        cleaned['course'] = course

    return cleaned


class StudentListCreateAPI(APIView):
    """List students or create a new one."""

    def get(self, request):
        students = Student.objects.select_related('course').all()
        dtos = [StudentDTO.from_model(student).to_dict() for student in students]
        return Response(dtos, status=status.HTTP_200_OK)

    def post(self, request):
        try:
            cleaned = _validate_student_payload(request.data)
        except ValidationError as exc:
            message = exc.messages[0] if hasattr(exc, 'messages') and exc.messages else str(exc)
            return Response({'error': message}, status=status.HTTP_400_BAD_REQUEST)

        student = Student.objects.create(**cleaned)
        dto = StudentDTO.from_model(student)
        return Response(dto.to_dict(), status=status.HTTP_201_CREATED)


class StudentDetailAPI(APIView):
    """Retrieve, update, or delete a student by id."""

    def get(self, request, pk):
        student = get_object_or_404(Student.objects.select_related('course'), pk=pk)
        dto = StudentDTO.from_model(student)
        return Response(dto.to_dict(), status=status.HTTP_200_OK)

    def put(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        try:
            cleaned = _validate_student_payload(request.data, for_update=True)
        except ValidationError as exc:
            message = exc.messages[0] if hasattr(exc, 'messages') and exc.messages else str(exc)
            return Response({'error': message}, status=status.HTTP_400_BAD_REQUEST)

        for key, value in cleaned.items():
            setattr(student, key, value)
        student.save()
        dto = StudentDTO.from_model(student)
        return Response(dto.to_dict(), status=status.HTTP_200_OK)

    def delete(self, request, pk):
        student = get_object_or_404(Student, pk=pk)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
