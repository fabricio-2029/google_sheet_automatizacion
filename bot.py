import gspread
from oauth2client.service_account import ServiceAccountCredentials

def main():
    # 1. Configuración de permisos para Google
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    
    try:
        # 2. Cargamos las credenciales del archivo JSON
        # IMPORTANTE: El archivo debe llamarse exactamente 'credentials.json'
        creds = ServiceAccountCredentials.from_json_keyfile_name('credentials.json', scope)
        client = gspread.authorize(creds)

        # 3. Abrimos el documento usando TU URL específica
        # Usar la URL es mejor que el nombre porque no falla por tildes o espacios
        url_tu_planilla = 'https://docs.google.com/spreadsheets/d/1iBRuZLR45rMA2XgfNX2GypG0qu1R2rCJ7QNiJOu0EKA/edit?gid=0#gid=0'
        spreadsheet = client.open_by_url(url_tu_planilla)
        
        # 4. Seleccionamos la primera pestaña (el índice 0 es la primera hoja)
        sheet = spreadsheet.get_worksheet(0) 
        
        # 5. Traemos todos los datos de la planilla
        datos = sheet.get_all_values()
        
        if not datos:
            print("\n--- ¡CONEXIÓN OK, PERO LA HOJA ESTÁ VACÍA! ---")
        else:
            print("\n--- ¡CONEXIÓN EXITOSA! DATOS RECUPERADOS: ---")
            # Recorremos la lista de datos para mostrarla en la terminal
            for fila in datos:
                print(fila)
            
    except Exception as e:
        # PASO CRUCIAL SI HAY ERROR:
        # Si sale un error aquí, lo primero es ir al botón "Compartir" en Google Sheets
        # y agregar el "client_email" que figura dentro de tu credentials.json como EDITOR.
        print(f"\nOcurrió un error: {e}")

if __name__ == "__main__":
    main()