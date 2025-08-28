import flet as ft
from rembg import remove
from PIL import Image
import io
import os

# Carpeta donde se guardan los resultados
OUTPUT_DIR = os.path.join("assets", "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def main(page: ft.Page):
    page.title = "Quitar fondo con Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    # Widgets de interfaz
    img_original = ft.Image(width=250, height=250, fit=ft.ImageFit.CONTAIN)
    img_resultado = ft.Image(width=250, height=250, fit=ft.ImageFit.CONTAIN)
    status_text = ft.Text("", color="green")

    def on_file_picked(e: ft.FilePickerResultEvent):
        if e.files:
            file_path = e.files[0].path
            status_text.value = f"Imagen cargada: {file_path}"
            img_original.src = file_path
            img_original.update()
            status_text.update()

            # Abrir y procesar imagen
            with open(file_path, "rb") as f:
                input_bytes = f.read()
                output_bytes = remove(input_bytes)

            # Guardar resultado
            output_path = os.path.join(
                OUTPUT_DIR, f"resultado_{os.path.basename(file_path)}"
            )
            with open(output_path, "wb") as f:
                f.write(output_bytes)

            # Mostrar imagen procesada en la app
            img_resultado.src_base64 = base64_encode(output_bytes)
            img_resultado.update()
            status_text.value = f"Fondo eliminado y guardado en: {output_path}"
            status_text.update()

    # Función auxiliar para convertir bytes en base64 (mostrar en Flet)
    def base64_encode(data: bytes) -> str:
        import base64

        return "data:image/png;base64," + base64.b64encode(data).decode("utf-8")

    file_picker = ft.FilePicker(on_result=on_file_picked)
    page.overlay.append(file_picker)

    # Layout
    page.add(
        ft.Column(
            [
                ft.Text("Quitar fondo de una imagen 🖼️", size=20, weight="bold"),
                ft.ElevatedButton(
                    "Seleccionar imagen",
                    icon=ft.Icons.UPLOAD_FILE,
                    on_click=lambda _: file_picker.pick_files(
                        allow_multiple=False, file_type=ft.FilePickerFileType.IMAGE
                    ),
                ),
                ft.Row([img_original, img_resultado], alignment="center"),
                status_text,
            ],
            horizontal_alignment="center",
        )
    )
if __name__ == "__main__":
    ft.app(target=main)

