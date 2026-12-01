APK de teste 0.4.0+6: integração seletiva do ZIP enviado pelo usuário ao Flutter existente do Radar Promo Brasil.

Inclui identidade azul, atalhos expansíveis de busca, cards com ação de alerta/cópia de cupom, alertas locais por preço e loja, cupons pessoais persistentes e diretório informativo de marketplaces. Categorias reais preservadas; nenhum recurso de popularidade ou integração ativa foi simulado. React/Firebase do portal recebido não substitui o backend/Supabase do aplicativo.

Fonte: repositório radar-promo-brasil, branch fix/android-consolidation-20261126, PR #221. Este repositório é somente a distribuição do pacote.

Versão para ARM64, Android 7/API24 ou superior (target36), compilação debug de teste, assinada com o certificado original preservado. Não é release de produção nem homologação das 25 auditorias. A versão/code e assinatura serão verificadas no APK publicado; SHA256SUMS contém o checksum do arquivo.

Instale como atualização sobre a versão com a mesma assinatura. Evite desinstalar para preservar dados locais. Instalação/atualização em aparelho, TalkBack e desempenho real não foram homologados nesta tarefa.

Alertas são locais, verificados ao abrir/atualizar o aplicativo; não há promessa de push com o app encerrado. O diretório de marketplaces não comprova conexão das contas. Backend existente e links de afiliados/SubIDs foram mantidos. O Hatchable ainda retorna 429 por quota e o feed pode não ter ofertas elegíveis; essa limitação externa não foi mascarada.

Nenhuma migração, alteração de credencial, troca de banco, exclusão de recurso ou envio real de oferta/mensagem foi feito.

Verificado no binário: versão0.4.0/code6; pacotebr.com.radarpromo.radar_promo_ofertas;83.037.002bytes; SHA256d495985881b152641a183025084ad1289523b37ffb7eede59a4a8f1c67dd2fdb. CertificadoSHA256c5f6176299c7cf0775050e36c84c1ac54e605a22b3d1c687f1ef541729fcd5a4. ZIP íntegro, somenteARM64 e bibliotecas nativas alinhadas em16KB.

Fonte bd9421b8b32697cd6d1aa0ef4ad156f6e9558078. Build e107testes Flutter aprovados: https://github.com/emersongabriel29-pixel/radar-promo-brasil/actions/runs/46655709975 . Backend259testes/3e2e e audit0vulnerabilidades aprovados.
