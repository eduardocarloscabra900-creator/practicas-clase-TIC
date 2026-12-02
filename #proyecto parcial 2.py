#proyecto paecial 2

using System;
using System.Collections.Generic;
using System.Linq;

class Producto
{
    public string Nombre;
    public decimal Precio;
    public int Existencia;
}

class Program
{
    static List<Producto> productos = new List<Producto>();
    static decimal ventasTotales = 0;

    static void Main()
    {
        CargarProductos();

        int opcion;

        do
        {
            Console.Clear();
            Console.ForegroundColor = ConsoleColor.Green;
            Console.WriteLine("================================");
            Console.WriteLine("        MI TIENDITA");
            Console.WriteLine("================================");
            Console.ResetColor();

            Console.WriteLine("1. Ver productos");
            Console.WriteLine("2. Registrar producto");
            Console.WriteLine("3. Realizar venta");
            Console.WriteLine("4. Consultar inventario");
            Console.WriteLine("5. Ver ventas totales");
            Console.WriteLine("6. Salir");
            Console.WriteLine("--------------------------------");
            Console.Write("Selecciona una opcion: ");

            if (!int.TryParse(Console.ReadLine(), out opcion))
                opcion = 0;

            switch (opcion)
            {
                case 1:
                    VerProductos();
                    break;

                case 2:
                    RegistrarProducto();
                    break;

                case 3:
                    RealizarVenta();
                    break;

                case 4:
                    ConsultarInventario();
                    break;

                case 5:
                    Console.WriteLine(
                        $"\nVentas totales: ${ventasTotales:F2}");
                    Pausa();
                    break;

                case 6:
                    Console.WriteLine("\nGracias por visitar Mi Tiendita.");
                    break;

                default:
                    Console.WriteLine("Opcion no valida.");
                    Pausa();
                    break;
            }

        } while (opcion != 6);
    }

    static void CargarProductos()
    {
        productos.Add(new Producto {
            Nombre = "Coca-Cola", Precio = 20, Existencia = 30
        });

        productos.Add(new Producto {
            Nombre = "Sabritas", Precio = 18, Existencia = 25
        });

        productos.Add(new Producto {
            Nombre = "Galletas", Precio = 15, Existencia = 20
        });

        productos.Add(new Producto {
            Nombre = "Leche", Precio = 28, Existencia = 15
        });

        productos.Add(new Producto {
            Nombre = "Agua", Precio = 12, Existencia = 30
        });
    }

    static void VerProductos()
    {
        Console.Clear();
        Console.WriteLine("===== PRODUCTOS =====");

        foreach (var p in productos)
        {
            Console.WriteLine(
                $"{p.Nombre} | Precio: ${p.Precio:F2} | Stock: {p.Existencia}");
        }

        Pausa();
    }

    static void RegistrarProducto()
    {
        Console.Clear();
        Console.WriteLine("===== REGISTRAR PRODUCTO =====");

        Console.Write("Nombre: ");
        string nombre = Console.ReadLine() ?? "";

        if (string.IsNullOrWhiteSpace(nombre) ||
            productos.Any(p => p.Nombre.Equals(
                nombre, StringComparison.OrdinalIgnoreCase)))
        {
            Console.WriteLine("Nombre vacio o producto repetido.");
            Pausa();
            return;
        }

        Console.Write("Precio: ");
        if (!decimal.TryParse(Console.ReadLine(), out decimal precio)
            || precio <= 0)
        {
            Console.WriteLine("Precio no valido.");
            Pausa();
            return;
        }

        Console.Write("Existencia: ");
        if (!int.TryParse(Console.ReadLine(), out int existencia)
            || existencia < 0)
        {
            Console.WriteLine("Cantidad no valida.");
            Pausa();
            return;
        }

        productos.Add(new Producto {
            Nombre = nombre,
            Precio = precio,
            Existencia = existencia
        });

        Console.WriteLine("Producto registrado correctamente.");
        Pausa();
    }

    static void RealizarVenta()
    {
        Console.Clear();
        Console.WriteLine("===== REALIZAR VENTA =====");

        decimal total = 0;
        var carrito = new List<(Producto producto, int cantidad)>();

        while (true)
        {
            Console.WriteLine("\nProductos disponibles:");

            for (int i = 0; i < productos.Count; i++)
            {
                var p = productos[i];
                Console.WriteLine(
                    $"{i + 1}. {p.Nombre} - ${p.Precio:F2} - Stock: {p.Existencia}");
            }

            Console.WriteLine("0. Terminar compra");
            Console.Write("Selecciona producto: ");

            if (!int.TryParse(Console.ReadLine(), out int opcion))
            {
                Console.WriteLine("Opcion incorrecta.");
                continue;
            }

            if (opcion == 0)
                break;

            if (opcion < 1 || opcion > productos.Count)
            {
                Console.WriteLine("Producto no encontrado.");
                continue;
            }

            Producto producto = productos[opcion - 1];

            Console.Write("Cantidad: ");
            if (!int.TryParse(Console.ReadLine(), out int cantidad)
                || cantidad <= 0)
            {
                Console.WriteLine("Cantidad incorrecta.");
                continue;
            }

            int yaAgregados = carrito
                .Where(x => x.producto == producto)
                .Sum(x => x.cantidad);

            if (cantidad + yaAgregados > producto.Existencia)
            {
                Console.WriteLine("No hay suficiente inventario.");
                continue;
            }

            carrito.Add((producto, cantidad));
            total += producto.Precio * cantidad;

            Console.WriteLine($"Agregado. Total: ${total:F2}");
        }

        if (carrito.Count == 0)
        {
            Console.WriteLine("Compra cancelada.");
            Pausa();
            return;
        }

        Console.WriteLine($"\nTOTAL A PAGAR: ${total:F2}");
        Console.Write("Dinero recibido: ");

        if (!decimal.TryParse(Console.ReadLine(), out decimal pago)
            || pago < total)
        {
            Console.WriteLine("Pago insuficiente o incorrecto.");
            Pausa();
            return;
        }

        foreach (var item in carrito)
        {
            item.producto.Existencia -= item.cantidad;
        }

        decimal cambio = pago - total;
        ventasTotales += total;

        Console.WriteLine("\n========= TICKET =========");

        foreach (var item in carrito)
        {
            Console.WriteLine(
                $"{item.producto.Nombre} x {item.cantidad} = ${item.producto.Precio * item.cantidad:F2}");
        }

        Console.WriteLine("--------------------------");
        Console.WriteLine($"TOTAL: ${total:F2}");
        Console.WriteLine($"PAGO: ${pago:F2}");
        Console.WriteLine($"CAMBIO: ${cambio:F2}");
        Console.WriteLine("==========================");
        Console.WriteLine("¡Gracias por su compra!");

        Pausa();
    }

    static void ConsultarInventario()
    {
        Console.Clear();
        Console.WriteLine("===== INVENTARIO =====");

        foreach (var p in productos)
        {
            string estado = p.Existencia <= 5
                ? "POCAS EXISTENCIAS"
                : "Disponible";

            Console.WriteLine(
                $"{p.Nombre} | Stock: {p.Existencia} | {estado}");
        }

        Pausa();
    }

    static void Pausa()
    {
        Console.WriteLine("\nPresiona ENTER para continuar...");
        Console.ReadLine();
    }
}


