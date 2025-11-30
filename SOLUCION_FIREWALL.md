# ⚠️ PROBLEMA IDENTIFICADO: FIREWALL BLOQUEANDO SMTP

## 🔍 Diagnóstico del Problema

**Error encontrado:** `TimeoutError - No se puede conectar al servidor SMTP de Gmail`

**Causa:** Tu firewall o antivirus está **bloqueando** las conexiones SMTP salientes.

Se probaron ambas configuraciones:
- ❌ Puerto 587 (TLS) - **BLOQUEADO**
- ❌ Puerto 465 (SSL) - **BLOQUEADO**

---

## ✅ SOLUCIONES (Elige una)

### Solución 1: Desactivar Temporalmente el Antivirus/Firewall ⚡ (MÁS RÁPIDA)

1. **Desactiva temporalmente** tu antivirus (Windows Defender o el que uses)
2. **Desactiva el Firewall de Windows:**
   - Ve a `Panel de Control` → `Sistema y Seguridad` → `Firewall de Windows`
   - Haz clic en "Activar o desactivar Firewall de Windows"
   - Desactiva para red privada (temporalmente)

3. **Ejecuta la prueba:**
   ```bash
   python test_email.py
   ```

4. **Reactiva la seguridad** una vez que confirmes que funciona

---

### Solución 2: Agregar Excepción en el Firewall 🛡️ (MÁS SEGURA)

#### Para Windows Defender Firewall:

1. Abre **Windows Defender Firewall con seguridad avanzada**
2. Haz clic en **"Reglas de salida"**
3. Haz clic en **"Nueva regla..."**
4. Configuración:
   - Tipo: **Puerto**
   - Protocolo: **TCP**
   - Puerto remoto específico: **587,465**
   - Acción: **Permitir la conexión**
   - Perfil: **Todos**
   - Nombre: **"Gmail SMTP para Las Gilces"**

5. Ejecuta la prueba de nuevo

---

### Solución 3: Usar Modo Consola (SIN ENVÍO REAL) 💻

Si solo quieres probar el sistema sin enviar correos reales:

**Edita el archivo `.env` y cambia:**
```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

**Ventaja:** Los correos se mostrarán en la consola del servidor, no necesitas conexión SMTP.

**Desventaja:** No se envían correos reales.

---

## 🧪 Para Probar Después de Aplicar Solución

1. **Ejecuta el script de prueba:**
   ```bash
   cd c:\Users\gabri\.gemini\antigravity\scratch\las-gilces-tourism
   venv\Scripts\activate
   python test_email.py
   ```

2. **Deberías ver:**
   ```
   ✅ ¡Correo enviado exitosamente!
   📧 Revisa tu bandeja: darkwolfaragundi@gmail.com
   ```

3. **Reinicia el servidor Django:**
   ```bash
   python manage.py runserver
   ```

4. **Prueba el formulario de contacto:**
   - Ve a: http://localhost:8000/contacto/
   - Envía un mensaje
   - Revisa tu correo

---

## 🔧 Verificar Estado Actual

**Ejecuta este comando para ver si conecta:**
```bash
python test_email.py
```

---

## 📝 Archivo de Configuración Actual

Tu archivo `.env` está configurado con:
- **EMAIL_HOST:** smtp.gmail.com
- **EMAIL_PORT:** 465 (con SSL)
- **EMAIL_HOST_USER:** darkwolfaragundi@gmail.com
- **EMAIL_HOST_PASSWORD:** Configurada ✅

---

## 🆘 ¿Qué Solución Prefieres?

1. ⚡ **Solución Rápida:** Desactivar temporalmente firewall/antivirus
2. 🛡️ **Solución Segura:** Agregar excepción en el firewall
3. 💻 **Solución Alternativa:** Usar modo consola (sin envío real)

**Dime cuál prefieres y te guío paso a paso.** 🚀
