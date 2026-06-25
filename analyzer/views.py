from os import stat
from django.shortcuts import render
from django.http import JsonResponse
from .parser import extract_text
from .engine import analyze_resume

def index_view(request): 
    return render(request,'index.html')


def analyze_view(request):

    if request.method != 'POST':
        return JsonResponse({'error':"POST method only "},status=405)

    #getting the jd and resume from the form:
    jd=request.POST.get('jd','').strip()
    resume_file=request.FILES.get('resume')

    #  validatng tyhe docs
    if not resume_file or not jd:
        return JsonResponse({
            'error':'Missing Job Description or resume file'
        }, status=400 )

    if not resume_file.name.lower().endswith('.pdf'):
        return JsonResponse(
            {'error' : 'Upload PDF file ' 
            },
            status=400
        )    

    try:
        # parsing the resume
        resume_text= extract_text(resume_file)
        if not resume_text:
            return JsonResponse(
                {
                    'error':'Coud not extract text from the PDF'
                },
                status= 400
            )

        result = analyze_resume(resume_text,jd)

        # resturning result as json
        return JsonResponse(result)

    except Exception as e:
        return JsonResponse (
            {
                'error': str(e)
            },
            status = 500
        )        



    


    


