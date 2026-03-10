import asyncio
from typing import Optional
from core.utils.logger import logger
from core.services.supabase import DBConnection
from core.utils.reqaly_default_agent_service import ReqalyDefaultAgentService

_installation_cache = set()
_installation_in_progress = set()

async def ensure_reqaly_installed(account_id: str) -> None:
    if account_id in _installation_cache:
        return
    
    if account_id in _installation_in_progress:
        return
    
    try:
        _installation_in_progress.add(account_id)
        
        # Use singleton - already initialized at startup
        db = DBConnection()
        client = await db.client
        
        existing = await client.from_('agents').select('agent_id').eq(
            'account_id', account_id
        ).eq('metadata->>is_reqaly_default', 'true').limit(1).execute()
        
        if existing.data:
            _installation_cache.add(account_id)
            logger.debug(f"Reqaly already installed for account {account_id}")
            return
        
        logger.info(f"Installing Reqaly agent for account {account_id}")
        service = ReqalyDefaultAgentService(db)
        agent_id = await service.install_reqaly_agent_for_user(account_id, replace_existing=False)
        
        if agent_id:
            _installation_cache.add(account_id)
            logger.info(f"Successfully installed Reqaly agent {agent_id} for account {account_id}")
        else:
            logger.warning(f"Failed to install Reqaly agent for account {account_id}")
            
    except Exception as e:
        logger.error(f"Error ensuring Reqaly installation for {account_id}: {e}")
    finally:
        _installation_in_progress.discard(account_id)


def trigger_reqaly_installation(account_id: str) -> None:
    try:
        asyncio.create_task(ensure_reqaly_installed(account_id))
    except RuntimeError:
        pass

