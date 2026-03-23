package main

import (
	"fmt"
	"log"
	"os"
	"os/exec"
)

func runCommand(name string, args ...string) error {
	cmd := exec.Command(name, args...)
	cmd.Stdout = os.Stdout
	cmd.Stderr = os.Stderr
	fmt.Printf("> Running: %s %v\n", name, args)
	return cmd.Run()
}

func main() {
	// Paths to binaries (using temporary paths identified)
	gitPath := "C:\\Users\\PC\\git-temp\\cmd\\git.exe"
	
	// Project directory
	projectDir := "C:\\Users\\PC\\.gemini\\antigravity\\scratch\\ProjectExpressionReport"
	err := os.Chdir(projectDir)
	if err != nil {
		log.Fatalf("Failed to change directory: %v", err)
	}

	fmt.Println("=== ProjectExpressionReport GitHub Uploader (Go) ===")

	// 1. Initialize Git
	if _, err := os.Stat(".git"); os.IsNotExist(err) {
		if err := runCommand(gitPath, "init"); err != nil {
			log.Fatalf("Git init failed: %v", err)
		}
	}

	// 2. Add Remote
	// Check if remote already exists
	_ = runCommand(gitPath, "remote", "remove", "origin") // Clean start
	repoURL := "https://github.com/inha20/ProjectExpressionReport.git"
	if err := runCommand(gitPath, "remote", "add", "origin", repoURL); err != nil {
		log.Fatalf("Git remote add failed: %v", err)
	}

	// 3. Add Files
	if err := runCommand(gitPath, "add", "."); err != nil {
		log.Fatalf("Git add failed: %v", err)
	}

	// 4. Commit
	commitMsg := "Refactor: NLP System level structure improvement and non-developer convenience"
	if err := runCommand(gitPath, "commit", "-m", commitMsg); err != nil {
		// If nothing to commit, ignore
		fmt.Println("Warning: Commit failed (maybe nothing to commit?)")
	}

	// 5. Push
	fmt.Println("\nAttempting to push to main branch...")
	fmt.Println("Note: If authentication is required, you may need to provide a Personal Access Token.")
	
	// Set default branch name to main
	_ = runCommand(gitPath, "branch", "-M", "main")
	
	if err := runCommand(gitPath, "push", "-u", "origin", "main", "--force"); err != nil {
		fmt.Printf("\nPush failed: %v\n", err)
		fmt.Println("Check your GitHub credentials or Personal Access Token.")
	} else {
		fmt.Println("\nSuccessfully uploaded to GitHub!")
	}
}
