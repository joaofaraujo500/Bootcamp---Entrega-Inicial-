import typer
from rich.console import Console
from rich.table import Table

from .core import ExpenseManager

app = typer.Typer(help="Gerenciador Simples de Gastos Pessoais CLI")
console = Console()
manager = ExpenseManager()

@app.command()
def add(
    amount: float = typer.Argument(..., help="Valor do gasto"),
    category: str = typer.Argument(..., help="Categoria (ex: Alimentacao, Transporte)"),
    description: str = typer.Argument(..., help="Descricao breve do gasto")
):
    """Adiciona um novo gasto."""
    try:
        expense = manager.add_expense(amount, category, description)
        console.print(f"[green]Sucesso![/green] Gasto de R${expense.amount:.2f} adicionado na categoria '{expense.category}'.")
    except ValueError as e:
        console.print(f"[red]Erro:[/red] {str(e)}")

@app.command()
def list():
    """Lista todos os gastos registrados."""
    expenses = manager.list_expenses()
    
    if not expenses:
        console.print("[yellow]Nenhum gasto registrado ainda.[/yellow]")
        return
        
    table = Table(title="Lista de Gastos")
    table.add_column("ID", justify="right", style="cyan", no_wrap=True)
    table.add_column("Data", style="magenta")
    table.add_column("Categoria", style="blue")
    table.add_column("Descricao", style="white")
    table.add_column("Valor (R$)", justify="right", style="green")

    total = 0.0
    for exp in expenses:
        table.add_row(
            str(exp.id), 
            exp.date_added, 
            exp.category, 
            exp.description, 
            f"{exp.amount:.2f}"
        )
        total += exp.amount

    console.print(table)
    console.print(f"[bold]Total Geral: R${total:.2f}[/bold]")

@app.command()
def remove(expense_id: int = typer.Argument(..., help="ID do gasto a ser removido")):
    """Remove um gasto pelo seu ID."""
    success = manager.remove_expense(expense_id)
    if success:
        console.print(f"[green]Sucesso![/green] Gasto {expense_id} removido.")
    else:
        console.print(f"[red]Erro:[/red] Gasto com ID {expense_id} nao encontrado.")

@app.command()
def summary():
    """Mostra um resumo dos gastos por categoria."""
    summary_data = manager.get_summary_by_category()
    
    if not summary_data:
        console.print("[yellow]Nenhum dado para resumir.[/yellow]")
        return
        
    table = Table(title="Resumo por Categoria")
    table.add_column("Categoria", style="blue")
    table.add_column("Total (R$)", justify="right", style="green")
    
    for category, total in summary_data.items():
        table.add_row(category, f"{total:.2f}")
        
    console.print(table)

@app.command()
def convert():
    """Converte o total de gastos de BRL para USD e EUR em tempo real."""
    console.print("[cyan]Buscando cotações atuais na Frankfurter API...[/cyan]")
    try:
        totals = manager.get_converted_totals()
        if totals["BRL"] == 0:
            console.print("[yellow]Nenhum gasto registrado para converter.[/yellow]")
            return
            
        table = Table(title="Conversão do Total de Gastos")
        table.add_column("Moeda", style="blue")
        table.add_column("Total", justify="right", style="green")
        
        table.add_row("BRL (Real)", f"R$ {totals['BRL']:.2f}")
        table.add_row("USD (Dólar)", f"$ {totals['USD']:.2f}")
        table.add_row("EUR (Euro)", f"€ {totals['EUR']:.2f}")
        
        console.print(table)
    except Exception as e:
        console.print(f"[red]Erro:[/red] Não foi possível obter as cotações: {str(e)}")

if __name__ == "__main__":
    app()
