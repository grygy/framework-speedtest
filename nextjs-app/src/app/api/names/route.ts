import { NextRequest } from 'next/server';
import { NameController } from '../../../presentation/controllers/nameController';

const nameController = new NameController();

export async function POST(request: NextRequest) {
  return await nameController.createName(request);
}

export async function GET(request: NextRequest) {
  return await nameController.getAllNames();
}

// Configure runtime for optimal performance
export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';
