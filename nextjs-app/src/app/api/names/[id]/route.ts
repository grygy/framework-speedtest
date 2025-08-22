import { NextRequest } from 'next/server';
import { NameController } from '../../../../presentation/controllers/nameController';

const nameController = new NameController();

interface RouteParams {
  params: Promise<{ id: string }>;
}

export async function GET(request: NextRequest, context: RouteParams) {
  const { id } = await context.params;
  const numericId = parseInt(id);
  return await nameController.getName(numericId);
}

// Configure runtime for optimal performance
export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';
