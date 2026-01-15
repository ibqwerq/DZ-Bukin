# Update deployment
(Get-Content "deployment.yaml") -replace 'DESKTOP-HJ3ER8U', $env:COMPUTERNAME | Set-Content "deployment.yaml"

# Clean everything
kubectl delete deployment capital-country-app --ignore-not-found=true
kubectl delete deployment capital-country --ignore-not-found=true
kubectl delete service capital-country-service --ignore-not-found=true
kubectl delete service capital-country --ignore-not-found=true
Start-Sleep -Seconds 3

# Build and deploy
docker build -t capital-country-app:latest .
minikube image load capital-country-app:latest
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml

# Wait
Write-Host "Waiting 25 seconds for application to start..."
Start-Sleep -Seconds 25

# Check status
Write-Host "`n--- Application Status ---"
kubectl get pods
kubectl get services

# Start port-forward in background
Write-Host "`n--- Starting Port Forward ---"
$job = Start-Job -ScriptBlock {
    kubectl port-forward service/capital-country-service 5999:8081
}
Start-Sleep -Seconds 5

# Open browser
$url = "http://localhost:5999"
Write-Host "Opening: $url"
Start-Process $url

Write-Host "`n--- Your application is now running ---"
Write-Host "URL: $url"
Write-Host "Student name should be visible: Bukin Ivan"
Write-Host "Computer name should be visible: $($env:COMPUTERNAME)"
Write-Host ""
Write-Host "Press Enter to stop port-forward and cleanup..."
Read-Host

# Cleanup
Stop-Job $job
Remove-Job $job
Write-Host "`nPort-forward stopped. To delete deployment:"
Write-Host "kubectl delete -f deployment.yaml -f service.yaml"