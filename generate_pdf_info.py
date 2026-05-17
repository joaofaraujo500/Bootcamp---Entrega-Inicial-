
def create_markdown_for_pdf():
    print("Preencha as informações para o documento de entrega:")
    nome = input("Seu nome completo: ")
    link_repo = input("Link do repositório público no GitHub: ")
    
    conteudo = f"""# Entrega do Projeto: Desenvolvimento Profissional de Software

**Aluno(a):** {nome}
**Projeto:** Gerenciador Simples de Gastos Pessoais (CLI)
**Link do Repositório (GitHub):** {link_repo}

## Breve Descrição da Proposta
O projeto é uma aplicação de Interface de Linha de Comando (CLI) escrita em Python, desenhada para ajudar pessoas a controlarem seus gastos do dia a dia de forma rápida e simples. Ele resolve o problema da desorganização financeira gerada por pequenos gastos não registrados.

O sistema conta com declaração de dependências, versionamento semântico (1.0.0), testes automatizados cobrindo os cenários principais, análise estática via linting e um workflow de Integração Contínua (CI) usando GitHub Actions.
"""
    
    with open("entrega.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
        
    print("\n✅ Arquivo 'entrega.md' gerado com sucesso na pasta atual!")
    print("👉 Instrução: Agora, você pode abrir esse arquivo e exportá-lo como PDF (usando o VS Code, um conversor online, ou apenas imprimindo para PDF).")

if __name__ == "__main__":
    create_markdown_for_pdf()
