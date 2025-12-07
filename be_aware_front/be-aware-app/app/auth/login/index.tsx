import { useState } from "react";
import { View, Text, TextInput, StyleSheet, TouchableOpacity } from "react-native";
import { router } from "expo-router";
import { login } from "../../services/auth";

export default function LoginScreen() {
  const [correo, setCorreo] = useState("");
  const [contrasena, setContrasena] = useState("");
  const [errorMessage, setErrorMessage] = useState("");
async function handleLogin() {
  setErrorMessage("");

  // Validaciones
  if (!correo || !contrasena) {
    return setErrorMessage("Todos los campos son obligatorios");
  }

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(correo)) {
    return setErrorMessage("Por favor ingresa un correo válido");
  }

  try {
    const response = await login(correo, contrasena);

    if (response.error) {
      return setErrorMessage(response.error);
    }

    // Guardar tokens en Asyncstorage o estado global
    console.log("Login exitoso, tokens:", {
      access: response.access,
      refresh: response.refresh,
      usuario: response.usuario
    });

    // Redirigir al home (inactivo)
    router.replace("/(tabs)");
    
  } catch (err: unknown) {
    console.error("Error en login:", err);
    if (err instanceof Error) {
      setErrorMessage(err.message || "Credenciales incorrectas");
    } else if (typeof err === "string") {
      setErrorMessage(err);
    } else {
      setErrorMessage("Credenciales incorrectas");
    }
  }
}
  return (
    <View style={styles.container}>
      <Text style={styles.title}>Be Aware</Text>

      <View style={styles.card}>
        <Text style={styles.welcome}>Bienvenido de nuevo</Text>

        <Text style={styles.icon}>🔒</Text>

        {errorMessage !== "" && (
          <Text style={styles.errorText}>{errorMessage}</Text>
        )}

        <TextInput
          style={styles.input}
          placeholder="Correo Electrónico"
          placeholderTextColor="#999"
          value={correo}
          onChangeText={setCorreo}
        />

        <TextInput
          style={styles.input}
          placeholder="Contraseña"
          placeholderTextColor="#999"
          secureTextEntry
          value={contrasena}
          onChangeText={setContrasena}
        />

        <Text style={styles.forgot}>¿Olvidaste tu contraseña?</Text>

        <TouchableOpacity style={styles.button} onPress={handleLogin}>
          <Text style={styles.buttonText}>Iniciar Sesión</Text>
        </TouchableOpacity>

        <View style={styles.registerContainer}>
          <Text style={styles.noAccount}>¿No tienes cuenta?</Text>
          <TouchableOpacity onPress={() => router.push("/auth/register")}>
            <Text style={styles.register}>Regístrate aquí</Text>
          </TouchableOpacity>
        </View>
      </View>

      <Text style={styles.footer}>Be Happy :)</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#F4F5F9",
    justifyContent: "center",
    alignItems: "center",
    paddingHorizontal: 20,
  },
  title: {
    fontSize: 32,
    fontWeight: "700",
    marginBottom: 20,
    color: "#532E8A",
  },
  card: {
    width: "50%",
    backgroundColor: "#FFFFFF",
    padding: 25,
    borderRadius: 20,
    shadowColor: "#000",
    shadowOpacity: 0.1,
    shadowRadius: 10,
    elevation: 4,
    alignItems: "center",
  },
  welcome: {
    fontSize: 20,
    fontWeight: "600",
    marginBottom: 20,
  },
  icon: {
    fontSize: 40,
    marginBottom: 20,
  },
  errorText: {
    color: "red",
    fontSize: 14,
    fontWeight: "600",
    marginBottom: 10,
    textAlign: "center",
  },
  input: {
    width: "100%",
    backgroundColor: "#EFEFEF",
    borderRadius: 10,
    padding: 12,
    marginBottom: 15,
    fontSize: 16,
  },
  forgot: {
    alignSelf: "flex-end",
    fontSize: 13,
    color: "#666",
    marginBottom: 15,
  },
  button: {
    width: "100%",
    backgroundColor: "#532E8A",
    padding: 14,
    borderRadius: 10,
    alignItems: "center",
    marginBottom: 20,
  },
  buttonText: {
    color: "#FFF",
    fontSize: 16,
    fontWeight: "600",
  },
  registerContainer: {
    flexDirection: "row",
    gap: 5,
  },
  noAccount: {
    fontSize: 14,
    color: "#333",
  },
  register: {
    fontSize: 14,
    color: "#532E8A",
    textDecorationLine: "underline",
  },
  footer: {
    marginTop: 20,
    fontSize: 12,
    color: "#888",
  },
});
