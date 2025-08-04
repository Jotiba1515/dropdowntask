import os
import subprocess
from django.http import JsonResponse
from django.shortcuts import render
from django.conf import settings

# Folder with local .txt files
TXT_FOLDER = os.path.join(settings.BASE_DIR, 'txt_files')

# Fake Google Drive links (use real public URLs)
DRIVE_FILES = {
    "file1.txt": "https://drive.google.com/uc?id=YOUR_FILE_ID_1&export=download",
    "file2.txt": "https://drive.google.com/uc?id=YOUR_FILE_ID_2&export=download",
    "file3.txt": "https://drive.google.com/uc?id=YOUR_FILE_ID_3&export=download",
}

def index(request):
    filenames = list(DRIVE_FILES.keys())
    return render(request, 'index.html', context={'filenames': filenames})

def open_or_check_file(request):
    filename = request.GET.get('filename')
    file_path = os.path.join(TXT_FOLDER, filename)

    if os.path.exists(file_path):
        subprocess.Popen(['notepad', file_path])
        return JsonResponse({'status': 'opened'})
    else:
        return JsonResponse({
            'status': 'not_found',
            'url': DRIVE_FILES.get(filename)
        })
