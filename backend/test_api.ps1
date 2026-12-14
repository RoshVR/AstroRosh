# Script de prueba simple para la API de Astrologia - FASE 2
# Usar desde PowerShell

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "   PRUEBAS DE LA API DE ASTROLOGIA - FASE 2" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

$baseUrl = "http://localhost:8000"

# Test 1: Health Check
Write-Host "[1] Verificando salud del servicio..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/astro/health" -Method Get
    Write-Host "   [OK] Servicio activo: $($response.message)" -ForegroundColor Green
} catch {
    Write-Host "   [ERROR] Servidor no disponible. Asegurate de iniciar el servidor primero." -ForegroundColor Red
    exit 1
}

# Test 2: Geocodificacion
Write-Host "`n[2] Probando geocodificacion..." -ForegroundColor Yellow
try {
    $lugar = "Mexico City, Mexico"
    $response = Invoke-RestMethod -Uri "$baseUrl/api/astro/geocode/$lugar" -Method Get
    Write-Host "   [OK] Lugar: $($response.display_name)" -ForegroundColor Green
    Write-Host "       Coordenadas: $($response.latitude), $($response.longitude)" -ForegroundColor Gray
    Write-Host "       Zona horaria: $($response.timezone)" -ForegroundColor Gray
} catch {
    Write-Host "   [ERROR] $($_.Exception.Message)" -ForegroundColor Red
}

# Test 3: Carta Natal
Write-Host "`n[3] Calculando carta natal..." -ForegroundColor Yellow
try {
    $body = @{
        nombre = "Rosh"
        fecha = "1986-09-16"
        hora = "17:55"
        lugar = "Alvaro Obregon, Mexico"
    } | ConvertTo-Json

    $response = Invoke-RestMethod -Uri "$baseUrl/api/astro/natal-chart" -Method Post -Body $body -ContentType "application/json"
    
    Write-Host "   [OK] Carta natal calculada:" -ForegroundColor Green
    Write-Host "       Nombre: $($response.name)" -ForegroundColor Gray
    Write-Host "       Signo Solar: $($response.sun_sign)" -ForegroundColor Gray
    Write-Host "       Signo Lunar: $($response.moon_sign)" -ForegroundColor Gray
    Write-Host "       Ascendente: $($response.rising_sign)" -ForegroundColor Gray
    Write-Host "       Fecha: $($response.birth_data.date) $($response.birth_data.time)" -ForegroundColor Gray
    Write-Host "       Planetas encontrados: $($response.planets.Count)" -ForegroundColor Gray
    Write-Host "       Aspectos encontrados: $($response.aspects.Count)" -ForegroundColor Gray
} catch {
    Write-Host "   [ERROR] $($_.Exception.Message)" -ForegroundColor Red
}

# Test 4: Horoscopo Diario
Write-Host "`n[4] Obteniendo horoscopo diario..." -ForegroundColor Yellow
try {
    $body = @{
        signo_solar = "Virgo"
        fecha = "2026-02-05"
    } | ConvertTo-Json

    $response = Invoke-RestMethod -Uri "$baseUrl/api/astro/daily-horoscope" -Method Post -Body $body -ContentType "application/json"
    
    Write-Host "   [OK] Horoscopo obtenido:" -ForegroundColor Green
    Write-Host "       Signo: $($response.user_sun_sign)" -ForegroundColor Gray
    Write-Host "       Fecha: $($response.date)" -ForegroundColor Gray
    Write-Host "       Fase Lunar: $($response.moon_phase)" -ForegroundColor Gray
    Write-Host "       Luna en: $($response.moon_sign)" -ForegroundColor Gray
} catch {
    Write-Host "   [ERROR] $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n================================================" -ForegroundColor Cyan
Write-Host "   TODAS LAS PRUEBAS COMPLETADAS" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Para ver la documentacion interactiva, abre:" -ForegroundColor Yellow
Write-Host "   http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
