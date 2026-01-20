# Лабораторная работа: Minikube. Part 2

## Цель работы
Собрать простой HTTP-сервис, выпустить две версии в Docker Hub, развернуть обе версии в Minikube и настроить маршрутизацию через NGINX Ingress с canary-трафиком.

## Docker-образы
Образы приложения опубликованы в Docker Hub:
- Версия 1.0.0: `dmitriykyznetsov/mkapp:1.0.0`
- Версия 2.0.0: `dmitriykyznetsov/mkapp:2.0.0`

Версия передается через переменную окружения `APP_VERSION`.

## 2. Развёртывание в Minikube

1. Включить Ingress-контроллер:
```bash
minikube addons enable ingress
```

Создать namespace demo:

```bash
kubectl create namespace demo
```

Развернуть версии приложения:

```bash
kubectl apply -f k8s/app-v1-deployment.yaml
kubectl apply -f k8s/app-v2-deployment.yaml
```

Создать сервисы:

```bash
kubectl apply -f k8s/app-stable-service.yaml
kubectl apply -f k8s/app-canary-service.yaml
```

Настроить основной Ingress:

```bash
kubectl apply -f k8s/app-ingress.yaml
```

Настроить canary Ingress (20% трафика на v2):

```bash
kubectl apply -f k8s/app-canary-ingress.yaml
```

## 3. Проверка работы

Получить список Pod'ов:

```bash
kubectl get pods -n demo -o wide
```

Проверить сервисы:

```bash
kubectl get svc -n demo
```

Проверить Ingress:

```bash
kubectl get ingress -n demo
kubectl describe ingress app -n demo
kubectl describe ingress app-canary -n demo
```

Для тестирования в Windows, если app.local не работает:

```bash
kubectl port-forward -n demo svc/app-stable 8080:80
curl http://localhost:8080/
```

При многократных запросах можно увидеть распределение трафика v1/v2.