import os
import django
import time
from django.db import connection, reset_queries

# Setup Django Environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lms.settings')
django.setup()

from courses.models import Course

def run_demo():
    print("--- DEMO QUERY OPTIMIZATION ---")
    
    # 1. SKRIP YANG MENUNJUKKAN N+1 PROBLEM
    reset_queries()
    print("\n[Mengeksekusi N+1 Query...]")
    start = time.time()
    
    courses = Course.objects.all() # Query 1
    for course in courses:
        # Ini memicu query tambahan setiap kali loop untuk ambil nama kategori
        print(f"Kursus: {course.title} | Kategori: {course.category.name}") 
    
    end = time.time()
    n_plus_one_count = len(connection.queries)
    print(f"Waktu: {end - start:.4f} detik")
    print(f"Jumlah Query: {n_plus_one_count}")

    print("-" * 30)

    # 2. SKRIP DENGAN OPTIMIZED QUERIES (select_related)
    reset_queries()
    print("\n[Mengeksekusi Optimized Query (select_related)...]")
    start = time.time()
    
    # select_related melakukan SQL JOIN di awal
    courses_optimized = Course.objects.select_related('category').all() 
    for course in courses_optimized:
        print(f"Kursus: {course.title} | Kategori: {course.category.name}")
    
    end = time.time()
    optimized_count = len(connection.queries)
    print(f"Waktu: {end - start:.4f} detik")
    print(f"Jumlah Query: {optimized_count}")

    # 3. PERBANDINGAN QUERY COUNT
    print("\n--- KESIMPULAN ---")
    print(f"N+1 Problem: {n_plus_one_count} query")
    print(f"Optimized  : {optimized_count} query")
    print(f"Efisiensi  : {((n_plus_one_count - optimized_count) / n_plus_one_count) * 100:.0f}% lebih sedikit query!")

if __name__ == "__main__":
    run_demo()