from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Candidate
import json
from datetime import datetime

# Create your views here.
# upload resume + create candidate
@method_decorator(csrf_exempt, name='dispatch')
class CandidateCreateView(View):
    def post(self, request, *args, **kwargs):
        try:
            # Parse form data
            full_name = request.POST.get('full_name')
            dob = request.POST.get('dob')
            contact_number = request.POST.get('contact_number')
            address = request.POST.get('address')
            education = request.POST.get('education')
            graduation_year = request.POST.get('graduation_year')
            experience = request.POST.get('experience')
            skills = request.POST.get('skills')
            resume = request.FILES.get('resume')

            # Validate required fields
            if not all([full_name, dob, contact_number, address, education,
                       graduation_year, experience, skills, resume]):
                return JsonResponse(
                    {'error': 'All fields are required'},
                    status=400
                )

            # Validate experience
            experience_float = float(experience)
            if experience_float < 0:
                return JsonResponse(
                    {'error': 'Experience cannot be negative'},
                    status=400
                )
            if experience_float > 50:
                return JsonResponse(
                    {'error': 'Experience seems unrealistic'},
                    status=400
                )

            # Validate resume file size (max 5MB)
            max_size = 5 * 1024 * 1024
            if resume.size > max_size:
                return JsonResponse(
                    {'error': 'Resume file size should not exceed 5MB'},
                    status=400
                )

            # Create candidate
            candidate = Candidate.objects.create(
                full_name=full_name,
                dob=dob,
                contact_number=contact_number,
                address=address,
                education=education,
                graduation_year=int(graduation_year),
                experience=experience_float,
                skills=skills,
                resume=resume
            )

            return JsonResponse({
                'message': 'Candidate created successfully',
                'data': {
                    'id': candidate.id,
                    'full_name': candidate.full_name,
                    'dob': candidate.dob.strftime('%Y-%m-%d'),
                    'contact_number': candidate.contact_number,
                    'address': candidate.address,
                    'education': candidate.education,
                    'graduation_year': candidate.graduation_year,
                    'experience': candidate.experience,
                    'skills': candidate.skills,
                    'resume': candidate.resume.url if candidate.resume else None,
                    'created_at': candidate.created_at.isoformat(),
                }
            }, status=201)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

# list candidate + filters
class CandidateListView(View):
    def get(self, request, *args, **kwargs):
        queryset = Candidate.objects.all()

        # Filter by skill
        skill = request.GET.get('skill')
        if skill:
            queryset = queryset.filter(skills__icontains=skill)

        # Filter by experience
        experience = request.GET.get('experience')
        if experience:
            queryset = queryset.filter(experience=float(experience))

        # Filter by graduation year
        graduation_year = request.GET.get('graduation_year')
        if graduation_year:
            queryset = queryset.filter(graduation_year=int(graduation_year))

        # Serialize candidates
        candidates_data = [
            {
                'id': candidate.id,
                'full_name': candidate.full_name,
                'dob': candidate.dob.strftime('%Y-%m-%d'),
                'contact_number': candidate.contact_number,
                'address': candidate.address,
                'education': candidate.education,
                'graduation_year': candidate.graduation_year,
                'experience': candidate.experience,
                'skills': candidate.skills,
                'resume': candidate.resume.url if candidate.resume else None,
                'created_at': candidate.created_at.isoformat(),
            }
            for candidate in queryset
        ]

        return JsonResponse({'data': candidates_data}, status=200)

# get candidate by id
class CandidateDetailView(View):
    def get(self, request, pk, *args, **kwargs):
        candidate = get_object_or_404(Candidate, pk=pk)

        candidate_data = {
            'id': candidate.id,
            'full_name': candidate.full_name,
            'dob': candidate.dob.strftime('%Y-%m-%d'),
            'contact_number': candidate.contact_number,
            'address': candidate.address,
            'education': candidate.education,
            'graduation_year': candidate.graduation_year,
            'experience': candidate.experience,
            'skills': candidate.skills,
            'resume': candidate.resume.url if candidate.resume else None,
            'created_at': candidate.created_at.isoformat(),
        }

        return JsonResponse({'data': candidate_data}, status=200)

# delete candidate
@method_decorator(csrf_exempt, name='dispatch')
class CandidateDeleteView(View):
    def delete(self, request, pk, *args, **kwargs):
        candidate = get_object_or_404(Candidate, pk=pk)
        candidate.delete()

        return JsonResponse(
            {'message': 'Candidate deleted successfully'},
            status=200
        )

