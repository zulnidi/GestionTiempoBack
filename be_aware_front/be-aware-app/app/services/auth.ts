
const API_URL = "http://127.0.0.1:8000/api/usuarios";

export interface RegisterData {
  nombre: string;
  correo: string;
  contrasena: string;
  confirmar_contrasena: string;
  id_personalidad?: number | null;
  limite_diario?: number;
}

// ------------------ AYUDAS ------------------
const extractErrorMessage = (data: any): string => {
  if (typeof data === 'string') return data;
  if (Array.isArray(data)) return data.join(', ');
  
  if (typeof data === 'object' && data !== null) {
    // Campos comunes de error
    const fields = ['error', 'detail', 'message', 'non_field_errors'];
    for (const field of fields) {
      if (data[field]) {
        const error = data[field];
        if (typeof error === 'string') return error;
        if (Array.isArray(error)) return error[0];
      }
    }
    
    // Errores de campos específicos
    const fieldErrors: string[] = [];
    for (const [key, value] of Object.entries(data)) {
      if (Array.isArray(value) && value.length > 0) {
        fieldErrors.push(`${key}: ${value[0]}`);
      }
    }
    
    if (fieldErrors.length > 0) return fieldErrors.join('; ');
    return JSON.stringify(data);
  }
  
  return 'Error desconocido';
};

const handleRequest = async (url: string, options: RequestInit) => {
  const res = await fetch(url, options);
  const data = await res.json().catch(() => ({}));
  
  if (!res.ok) {
    throw new Error(extractErrorMessage(data));
  }
  
  return data;
};

// ------------------ REGISTRO ------------------
export async function register(data: RegisterData) {
  const payload = {
    ...data,
    limite_diario: data.limite_diario || 60,
    id_personalidad: null
  };

  console.log(' Registrando usuario:', { url: `${API_URL}/`, payload });

  try {
    const response = await handleRequest(`${API_URL}/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    console.log(' Registro exitoso:', response);
    return response;
  } catch (error: any) {
    console.error(' Error en registro:', error);
    throw error;
  }
}

// ------------------ LOGIN ------------------
export async function login(correo: string, contrasena: string) {
  console.log(' Login:', { url: `${API_URL}/login/`, correo });

  try {
    const response = await handleRequest(`${API_URL}/login/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ correo, contrasena }),
    });

    console.log(' Login exitoso, tokens recibidos');
    
    // Guardar tokens automáticamente
    if (response.access && response.refresh) {
      // Aquí puedes guardar en AsyncStorage o tu sistema de almacenamiento
      // AsyncStorage.setItem('access_token', response.access);
      // AsyncStorage.setItem('refresh_token', response.refresh);
      // AsyncStorage.setItem('user', JSON.stringify(response.usuario));
    }
    
    return response;
  } catch (error: any) {
    console.error(' Error en login:', error);
    throw error;
  }
}

// ------------------ LOGOUT ------------------
export function logout() {
  // Limpiar tokens
  // AsyncStorage.removeItem('access_token');
  // AsyncStorage.removeItem('refresh_token');
  // AsyncStorage.removeItem('user');
  console.log(' Sesión cerrada');
}