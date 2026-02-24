from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


console.print(Panel("Recetas de Cocina Sencilla", style="bold green"))

s
tabla = Table(title="Menú de Recetas")

tabla.add_column("Opción", style="cyan")
tabla.add_column("Receta", style="magenta")
tabla.add_column("Tiempo", style="yellow")

tabla.add_row("1", "Sandwich", "5 min")
tabla.add_row("2", "Huevo Frito", "7 min")
tabla.add_row("3", "Ensalada", "10 min")

console.print(tabla)


opcion = console.input("[bold blue]Elige una receta (1-3): [/bold blue]")

if opcion == "1":
    console.print(Panel(
        "Ingredientes:\n- Pan\n- Jamón\n- Queso\n\nPreparación:\nArmar el sandwich.",
        title="Sandwich",
        style="green"
    ))

elif opcion == "2":
    console.print(Panel(
        "Ingredientes:\n- Huevo\n- Aceite\n- Sal\n\nPreparación:\nFreír el huevo.",
        title="Huevo Frito",
        style="yellow"
    ))

elif opcion == "3":
    console.print(Panel(
        "Ingredientes:\n- Lechuga\n- Tomate\n- Sal\n\nPreparación:\nMezclar todo.",
        title="Ensalada",
        style="cyan"
    ))

else:
    console.print("[bold red]Opción no válida[/bold red]")