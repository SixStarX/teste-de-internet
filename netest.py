import speedtest
import time

def medir_velocidade():
    st = speedtest.Speedtest()

    print("Testando velocidade de download...")
    download = st.download() / 1_000_000  # Convertendo para Mbps
    print(f"Download: {download:.2f} Mbps")

    print("Testando velocidade de upload...")
    upload = st.upload() / 1_000_000  # Convertendo para Mbps
    print(f"Upload: {upload:.2f} Mbps")

    ping = st.results.ping
    print(f"Ping: {ping:.2f} ms")

    return download, upload, ping

def monitorar_uso(tempo_monitoramento=60, intervalo=5):
    tempo_total = 0
    total_download = 0
    total_upload = 0
    pings = []

    print(f"\nIniciando monitoramento por {tempo_monitoramento} segundos...\n")

    while tempo_total < tempo_monitoramento:
        download, upload, ping = medir_velocidade()

        total_download += download * (intervalo / 8)  # Convertendo para MB
        total_upload += upload * (intervalo / 8)      # Convertendo para MB
        pings.append(ping)

        print(f"\nTotal até agora:")
        print(f"Download: {total_download:.2f} MB")
        print(f"Upload: {total_upload:.2f} MB")
        print(f"Ping médio: {sum(pings)/len(pings):.2f} ms\n")

        tempo_total += intervalo
        if tempo_total < tempo_monitoramento:
            time.sleep(intervalo)

    print("\nResultado final:")
    print(f"Total de download: {total_download:.2f} MB")
    print(f"Total de upload: {total_upload:.2f} MB")
    print(f"Ping médio: {sum(pings)/len(pings):.2f} ms")

if __name__ == "__main__":
    print("Monitor de Uso de Internet")
    opcao = input("Deseja (1) um teste rápido ou (2) monitorar por um período? ")

    if opcao == "1":
        download, upload, ping = medir_velocidade()
        print("\nResultado:")
        print(f"Download: {download:.2f} Mbps")
        print(f"Upload: {upload:.2f} Mbps")
        print(f"Ping: {ping:.2f} ms")
    elif opcao == "2":
        duracao = int(input("Por quantos segundos deseja monitorar? "))
        intervalo = int(input("Intervalo entre testes (segundos): "))
        monitorar_uso(duracao, intervalo)
    else:
        print("Opção inválida.")