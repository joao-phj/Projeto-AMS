"""Demonstração do laboratório 01 da D4: uma função tipada e uma linha de resultado."""


def main() -> None:
    from ams.baseline import EstadoDaFrota, decidir

    leitura = {
        "data": "2026-03-02",
        "tipo_maquina": "PRENSA",
        "rotational_speed_rpm": 1500,
        "process_temperature_k": 305,
        "torque_nm": 30.0,
        "tool_wear_min": 50,
        "falhou_depois": 0,
    }
    print(f"resultado: decisão da linha de base = {decidir(leitura, EstadoDaFrota())}")


if __name__ == "__main__":
    main()
