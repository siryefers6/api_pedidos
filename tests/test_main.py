import os
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Este fixture permite realizar acciones para todos los test justo antes y despues de ejecutarlos
@pytest.fixture(autouse=True)
def limpiar_carpetas_videos_videos2():
    # Código que se ejecuta antes de cada test
    yield  # Aquí se ejecuta el test

    # Código que se ejecuta después del test (limpieza)
    for folder in ["uploads/videos", "uploads/videos2"]:
        if os.path.exists(folder):
            for file in os.listdir(folder):
                file_path = os.path.join(folder, file)
                if os.path.isfile(file_path):
                    os.remove(file_path)

def test_read_index():
    response = client.get('/')
    assert response.status_code == 200
    assert 'text/html' in response.headers['content-type']
    assert '<!DOCTYPE html>' in response.text
    assert 'Perfección… meta cambiante. Nunca se detiene. Puedo perseguir… nunca alcanzar.' in response.text


def test_upload_video_yeferson():
    video_content = b"fake content"
    filename = "video.mp4"
    nombre_enviado = "yeferson"

    files = {
        "file": (filename, video_content, "video/mp4")
    }

    # Campos de formulario
    data = {
        "nombre": nombre_enviado
    }

    # Usa "files", no "file"
    response = client.post("/upload_video", data=data, files=files)
    assert response.status_code == 200
    json_data = response.json()

    expected_path = f"uploads/videos/{nombre_enviado}_{filename}"
    assert json_data["mensaje"] == 'Video guardado'
    assert json_data["archivo"] == 'uploads/videos/yeferson_video.mp4'
    assert os.path.exists(expected_path)


def test_upload_video_harold():
    video_content = b"fake content"
    filename = "video.mp4"
    nombre_enviado = "harold"

    files = {
        "file": (filename, video_content, "video/mp4")
    }

    # Campos de formulario
    data = {
        "nombre": nombre_enviado
    }

    # Usa "files", no "file"
    response = client.post("/upload_video", data=data, files=files)
    assert response.status_code == 200
    json_data = response.json()

    expected_path = f"uploads/videos2/{nombre_enviado}_{filename}"
    assert json_data["mensaje"] == 'Video guardado'
    assert json_data["archivo"] == 'uploads/videos2/harold_video.mp4'
    assert os.path.exists(expected_path)

def test_get_source1():
    response = client.get('/source1')
    assert response.status_code == 200
    assert 'text/html' in response.headers['content-type']
    assert '</p>' in response.text

def test_get_source2():
    response = client.get('/source2')
    assert response.status_code == 200
    assert 'text/html' in response.headers['content-type']
    assert '</p>' in response.text


