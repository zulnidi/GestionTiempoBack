import { useState } from "react";
import { View, Text, TextInput, TouchableOpacity, Image, StyleSheet } from "react-native";
import { router } from "expo-router";
import { register } from "../../services/auth";

export default function RegisterScreen() {
  const [nombre, setNombre] = useState("");
  const [correo, setCorreo] = useState("");
  const [contrasena, setContrasena] = useState("");
  const [confirmacion, setConfirmacion] = useState("");

  const [errorMessage, setErrorMessage] = useState("");
  const [successMessage, setSuccessMessage] = useState("");

  // Registerscreen -modifica la función handleregister
  async function handleRegister() {
    setErrorMessage("");
    setSuccessMessage("");

    // Validaciones basicas por el lado del front
    if (!nombre || !correo || !contrasena || !confirmacion) {
      return setErrorMessage("Todos los campos son obligatorios.");
    }

    if (contrasena !== confirmacion) {
      return setErrorMessage("Las contraseñas no coinciden.");
    }

    // Validación rápida de email
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(correo)) {
      return setErrorMessage("Por favor ingresa un correo electrónico válido.");
    }

    // Validación rápida de nombre
    if (nombre.length < 2) {
      return setErrorMessage("El nombre debe tener al menos 2 caracteres.");
    }

    // Validación rápida de contraseña
    if (contrasena.length < 6) {
      return setErrorMessage("La contraseña debe tener al menos 6 caracteres.");
    }

    try {
    const data = await register({
      nombre,
      correo,
      contrasena,
      confirmar_contrasena: confirmacion,
    });

    if (data.error) {
      return setErrorMessage(data.error);
    }

    setSuccessMessage("Usuario creado exitosamente ");
    setTimeout(() => router.push("/auth/login"), 1500);

    }   catch (error: unknown) {
      console.error("Error:", error);
      if (error instanceof Error) {
        setErrorMessage(error.message || "No se pudo registrar, intenta de nuevo.");
      } else if (typeof error === "string") {
        setErrorMessage(error);
      } else {
        setErrorMessage("No se pudo registrar, intenta de nuevo.");
      }
    }
  }


  return (
    <View style={styles.container}>
      <Text style={styles.title}>Be Aware</Text>

      <View style={styles.card}>
        <Text style={styles.cardTitle}>Registro</Text>

        <Image
          source={{ uri: "https://cdn-icons-png.flaticon.com/512/847/847969.png" }}
          style={styles.avatar}
        />

        {errorMessage !== "" && <Text style={styles.errorText}>{errorMessage}</Text>}
        {successMessage !== "" && <Text style={styles.successText}>{successMessage}</Text>}

        <TextInput style={styles.input} placeholder="Nombre" onChangeText={setNombre} />
        <TextInput style={styles.input} placeholder="Correo Electrónico" onChangeText={setCorreo} />
        <TextInput style={styles.input} placeholder="Contraseña" secureTextEntry onChangeText={setContrasena} />
        <TextInput style={styles.input} placeholder="Confirmar Contraseña" secureTextEntry onChangeText={setConfirmacion} />

        <TouchableOpacity style={styles.button} onPress={handleRegister}>
          <Text style={styles.buttonText}>Regístrate</Text>
        </TouchableOpacity>

        <TouchableOpacity onPress={() => router.push("/auth/login")}>
          <Text style={styles.link}>¿Ya tienes una cuenta?</Text>
        </TouchableOpacity>
      </View>

      <Text style={styles.footer}>Be Happy :)</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: "#F6F6FA", alignItems: "center", justifyContent: "center", paddingHorizontal: 20 },
  title: { fontSize: 32, fontWeight: "bold", color: "#4A2C82", marginBottom: 10 },
  card: { width: "100%", maxWidth: 350, backgroundColor: "#fff", borderRadius: 20, padding: 25, alignItems: "center", shadowColor: "#000", shadowOpacity: 0.1, shadowRadius: 6, elevation: 5 },
  cardTitle: { fontSize: 20, fontWeight: "600", color: "#333", marginBottom: 10 },
  avatar: { width: 60, height: 60, marginBottom: 20 },
  input: { width: "100%", backgroundColor: "#E5E5E5", padding: 12, borderRadius: 12, marginVertical: 6 },
  errorText: { color: "red", marginBottom: 10, fontWeight: "600", textAlign: "center" },
  successText: { color: "green", marginBottom: 10, fontWeight: "600", textAlign: "center" },
  button: { width: "100%", backgroundColor: "#5C34A0", paddingVertical: 14, borderRadius: 12, alignItems: "center", marginTop: 10 },
  buttonText: { color: "#fff", fontWeight: "600" },
  link: { color: "#777", marginTop: 12 },
  footer: { marginTop: 20, color: "#6A4FBF", fontWeight: "500" },
});
