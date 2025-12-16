import requests

def download_file(url, destination):
    """
    Scarica un file da un URL e salvalo nella destinazione specificata.

    :param url: L'URL del file da scaricare.
    :param destination: Il percorso del file in cui salvare il file scaricato.
    """
    try:
        print(f"Inizio il download da {url}...")
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Solleva un'eccezione per risposte HTTP non valide

        with open(destination, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

        print(f"Download completato: {destination}")
    except requests.RequestException as e:
        print(f"Errore durante il download: {e}")

if __name__ == "__main__":
    # Esempio di utilizzo
    test_url = "https://example.com/file.zip"  # Sostituire con un URL reale
    destinazione_file = "file.zip"  # Sostituire con il percorso desiderato

    print("Avvio il download del file...")
    download_file(test_url, destinazione_file)
    print("Notifica: Download completato (DEBUG)")