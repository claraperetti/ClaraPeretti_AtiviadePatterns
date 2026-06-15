from computador_builder import ComputadorBuilder


computador_basico = (
    ComputadorBuilder()
    .set_processador("Intel Core i5")
    .set_memoria_ram("8GB")
    .set_armazenamento("256GB SSD")
    .build()
)

computador_gamer = (
    ComputadorBuilder()
    .set_processador("Intel Core i9")
    .set_memoria_ram("32GB")
    .set_armazenamento("1TB SSD")
    .set_placa_video("NVIDIA RTX 4070")
    .build()
)

print("----- Computador Básico -----")
computador_basico.exibir()

print("\n----- Computador Gamer -----")
computador_gamer.exibir()