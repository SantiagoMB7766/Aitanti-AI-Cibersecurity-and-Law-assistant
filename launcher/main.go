package main

import (
	"bufio"
	"embed"
	"fmt"
	"io"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"time"
)

//go:embed app/*
var app embed.FS

func cmd(exe string, args ...string) *exec.Cmd {
	c := exec.Command(exe, args...)
	c.Stdin = os.Stdin
	c.Stdout = os.Stdout
	c.Stderr = os.Stderr
	return c
}
func findPython() (string, []string, error) {
	for _, p := range [][]string{{"py", "-3"}, {"python3"}, {"python"}} {
		if runtime.GOOS != "windows" && p[0] == "py" {
			continue
		}
		path, e := exec.LookPath(p[0])
		if e != nil {
			continue
		}
		a := append(append([]string{}, p[1:]...), "-c", "import sys; sys.exit(sys.version_info < (3,10))")
		if exec.Command(path, a...).Run() == nil {
			return path, p[1:], nil
		}
	}
	return "", nil, fmt.Errorf("Instala Python 3.10+ desde https://www.python.org/downloads/windows/ y vuelve a abrir APOLO.")
}
func ollamaPath() (string, error) {
	if p, e := exec.LookPath("ollama"); e == nil {
		return p, nil
	}
	if runtime.GOOS == "windows" {
		p := filepath.Join(os.Getenv("LOCALAPPDATA"), "Programs", "Ollama", "ollama.exe")
		if st, e := os.Stat(p); e == nil && !st.IsDir() {
			return p, nil
		}
	}
	return "", fmt.Errorf("Instala y abre Ollama desde https://ollama.com/download/windows")
}
func available() bool {
	cl := &http.Client{Timeout: 2 * time.Second, Transport: &http.Transport{Proxy: nil}}
	r, e := cl.Get("http://127.0.0.1:11434/api/version")
	if e != nil {
		return false
	}
	defer r.Body.Close()
	io.Copy(io.Discard, r.Body)
	return r.StatusCode == 200
}
func run() error {
	check, prepare, nobrowser, interactive := false, false, false, len(os.Args) == 1
	for _, a := range os.Args[1:] {
		switch a {
		case "--check":
			check = true
		case "--prepare":
			prepare = true
		case "--no-browser":
			nobrowser = true
		case "--help":
			fmt.Println("APOLO.exe [--check | --prepare | --no-browser]")
			return nil
		default:
			return fmt.Errorf("Opción desconocida: %s", a)
		}
	}
	fmt.Println("APOLO LAW FIRM | Revisión contractual local")
	p, pa, e := findPython()
	if e != nil {
		return e
	}
	dir, e := os.MkdirTemp("", "apolo-local-")
	if e != nil {
		return e
	}
	defer os.RemoveAll(dir)
	entries, e := app.ReadDir("app")
	if e != nil {
		return e
	}
	for _, f := range entries {
		b, e := app.ReadFile("app/" + f.Name())
		if e != nil {
			return e
		}
		if e = os.WriteFile(filepath.Join(dir, f.Name()), b, 0600); e != nil {
			return e
		}
	}
	if check {
		c := cmd(p, append(pa, "-c", "import servidor,colmena; assert len(colmena.AGENTS)==6; print('APOLO: seis agentes disponibles')")...)
		c.Dir = dir
		return c.Run()
	}
	if interactive {
		fmt.Println("1. Preparar IA local (primera vez)\n2. Abrir APOLO (modelo instalado o reglas sin IA)\nPulsa 1 o 2 y después Intro:")
		s, _ := bufio.NewReader(os.Stdin).ReadString('\n')
		switch strings.TrimSpace(s) {
		case "1":
			prepare = true
		case "2":
		default:
			return fmt.Errorf("Elige 1 o 2.")
		}
	}
	if prepare {
		o, e := ollamaPath()
		if e != nil {
			return e
		}
		if !available() {
			return fmt.Errorf("Abre Ollama desde el menú Inicio y vuelve a ejecutar APOLO.exe.")
		}
		os.Setenv("OLLAMA_HOST", "127.0.0.1:11434")
		if exec.Command(o, "show", "qwen2.5:3b").Run() != nil {
			fmt.Println("Descargando qwen2.5:3b (requiere internet y espacio libre)...")
			if e = cmd(o, "pull", "qwen2.5:3b").Run(); e != nil {
				return e
			}
		}
	}
	os.Setenv("APOLO_MODEL", "qwen2.5:3b")
	fmt.Println("No cierres esta ventana durante la revisión.\nhttp://127.0.0.1:8765")
	a := append(append([]string{}, pa...), "servidor.py")
	if nobrowser {
		a = append(a, "--no-browser")
	}
	c := cmd(p, a...)
	c.Dir = dir
	return c.Run()
}
func main() {
	if e := run(); e != nil {
		fmt.Fprintln(os.Stderr, "\n", e)
		if len(os.Args) == 1 {
			fmt.Println("Pulsa Intro para cerrar.")
			bufio.NewReader(os.Stdin).ReadString('\n')
		}
		os.Exit(1)
	}
}
