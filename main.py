"""Точка входа для запуска поиска дубликатов товаров."""

import argparse
from pathlib import Path

from src.fuzzy_search import FuzzyDuplicateFinder


def main():
    parser = argparse.ArgumentParser(description="Нечёткий поиск дубликатов товаров")
    parser.add_argument("-c", "--catalog", type=str, default="data/catalog.txt",
                       help="Путь к файлу каталога товаров")
    parser.add_argument("-n", "--new-items", type=str, default="data/new_items.txt",
                       help="Путь к файлу новых товаров")
    parser.add_argument("-o", "--output", type=str, default="output/duplicates.json",
                       help="Путь для результата")
    parser.add_argument("-t", "--threshold", type=float, default=0.8,
                       help="Порог схожести (0-1, по умолчанию 0.8)")
    parser.add_argument("--no-preprocessing", action="store_true",
                       help="Отключить предобработку текста")
    args = parser.parse_args()
    
    try:
        if not 0 <= args.threshold <= 1:
            print("Ошибка: порог схожести должен быть в диапазоне от 0 до 1")
            return 1
        
        finder = FuzzyDuplicateFinder(
            similarity_threshold=args.threshold,
            use_preprocessing=not args.no_preprocessing
        )
        
        output_path = Path(args.output)
        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            print(f"Ошибка: не удалось создать директорию {output_path.parent}: {e}")
            return 1
        
        finder.process(
            catalog_file=args.catalog,
            new_items_file=args.new_items,
            output_file=str(output_path)
        )
        
        print(f"\n💾 Результат: {output_path}")
        return 0
    except (FileNotFoundError, PermissionError, ValueError, RuntimeError) as e:
        print(f"Ошибка: {e}")
        return 1
    except KeyboardInterrupt:
        print("\nПрервано пользователем")
        return 1
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        return 1


if __name__ == "__main__":
    main()
