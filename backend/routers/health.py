"""Health, readiness, and runtime status/performance endpoints."""
from fastapi import APIRouter

import main

router = APIRouter()


@router.get("/health")
async def health_check():
    return {
        "status": "ok",
        "message": "Backend is running",
        "spatial_source": "telemetry_reconstruction",
        "track_loaded": main.runtime_state.track_data is not None,
        "track_cache": main.runtime_state.current_track_name,
        "telemetry": main.telemetry_status_payload(),
    }


@router.get("/api/health")
async def api_health_check():
    return {
        "status": "ok",
        "service": main.BACKEND_SERVICE_NAME,
        "version": main.BACKEND_PHASE_VERSION,
        # ADR 0033, decisoes de 02/12: a barra de status mostra "demonstracao · IA ao volante"
        "demonstracao": main.DEMONSTRACAO,
    }


@router.get("/api/demonstracao")
async def get_demonstracao():
    """Decisoes de 02/12: o modo de demonstracao, as voltas dela (so na memoria) e as capturas."""
    return main.estado_da_demonstracao()


@router.post("/api/demonstracao/encerrar")
async def post_demonstracao_encerrar():
    """O iniciar_demonstracao.ps1 chama ao fechar a janela: a linha do fim no registro e as capturas paradas."""
    main.encerrar_a_demonstracao("a janela do app foi fechada")
    return main.estado_da_demonstracao()


@router.get("/api/runtime/status")
async def get_runtime_status():
    return main.runtime_status_payload()


@router.get("/api/runtime/performance")
async def get_runtime_performance():
    return main.runtime_performance_payload()
